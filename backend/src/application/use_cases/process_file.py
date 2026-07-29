from __future__ import annotations

import logging
from pathlib import Path

from src.application.ports.file_storage import FileStorage
from src.application.ports.unit_of_work import UnitOfWork
from src.core.config import Settings
from src.domain.entities import Alert, FileMetadata, StoredFile
from src.domain.enums import ProcessingStatus, ScanStatus
from src.domain.policies import alert_policy, threat_scan


logger = logging.getLogger(__name__)

_PDF_PAGE_MARKER = b"/Type /Page"
_PDF_MARKER_OVERLAP = len(_PDF_PAGE_MARKER) - 1


class ProcessFileUseCase:
    """Single-pass processing pipeline: scan + metadata + alert in one txn.

    Replaces the original three-step Celery chain. The file is opened at most
    once and only when metadata extraction actually needs the bytes (text or
    PDF). Scanning and alerting are pure DB-driven steps that ride on the same
    transaction, eliminating two broker round-trips and two DB connections per
    upload.
    """

    def __init__(
        self,
        *,
        uow: UnitOfWork,
        storage: FileStorage,
        settings: Settings,
    ) -> None:
        self._uow = uow
        self._storage = storage
        self._settings = settings

    async def execute(self, file_id: str) -> None:
        async with self._uow as uow:
            file = await uow.files.get(file_id)
            if file is None:
                logger.info("process_file skipped: file %s not found", file_id)
                return

            file.processing_status = ProcessingStatus.PROCESSING

            scan = threat_scan.evaluate(
                original_name=file.original_name,
                size=file.size,
                mime_type=file.mime_type,
                suspicious_extensions=self._settings.SUSPICIOUS_EXTENSIONS,
                suspicious_size_bytes=self._settings.SUSPICIOUS_SIZE_BYTES,
            )
            file.scan_status = scan.status
            file.scan_details = scan.details
            file.requires_attention = scan.requires_attention

            if not await self._storage.exists(file.stored_name):
                file.processing_status = ProcessingStatus.FAILED
                if file.scan_status is None:
                    file.scan_status = ScanStatus.FAILED
                file.scan_details = "stored file not found during metadata extraction"
            else:
                metadata = await self._extract_metadata(file)
                file.metadata_json = metadata.to_dict()
                file.processing_status = ProcessingStatus.PROCESSED

            await uow.files.update(file)

            draft = alert_policy.derive_alert(file)
            await uow.alerts.add(
                Alert(file_id=file.id, level=draft.level, message=draft.message)
            )

            await uow.commit()

    async def _extract_metadata(self, file: StoredFile) -> FileMetadata:
        extension = Path(file.original_name).suffix.lower()
        chunk_size = self._settings.UPLOAD_CHUNK_BYTES

        if file.mime_type.startswith("text/"):
            line_count = 0
            char_count = 0
            tail_was_cr = False
            async for chunk in self._storage.iter_text_lines(
                file.stored_name, chunk_size=chunk_size
            ):
                char_count += len(chunk)
                line_count += _count_newlines(chunk, tail_was_cr)
                tail_was_cr = chunk.endswith("\r")
            return FileMetadata(
                extension=extension,
                size_bytes=file.size,
                mime_type=file.mime_type,
                line_count=line_count,
                char_count=char_count,
            )

        if file.mime_type == "application/pdf":
            count = 0
            tail = b""
            async for chunk in self._storage.iter_bytes(
                file.stored_name, chunk_size=chunk_size
            ):
                window = tail + chunk
                count += window.count(_PDF_PAGE_MARKER)
                tail = window[-_PDF_MARKER_OVERLAP:] if _PDF_MARKER_OVERLAP else b""
            return FileMetadata(
                extension=extension,
                size_bytes=file.size,
                mime_type=file.mime_type,
                approx_page_count=max(count, 1),
            )

        return FileMetadata(
            extension=extension,
            size_bytes=file.size,
            mime_type=file.mime_type,
        )


def _count_newlines(chunk: str, prev_tail_was_cr: bool) -> int:
    """Count line terminators handling \\r, \\n, and \\r\\n splits across chunks."""
    if not chunk:
        return 0
    count = chunk.count("\n")
    count += chunk.count("\r")
    count -= chunk.count("\r\n")
    if prev_tail_was_cr and chunk.startswith("\n"):
        count -= 1
    return count
