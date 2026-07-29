from __future__ import annotations

from src.domain.entities import AlertDraft, StoredFile
from src.domain.enums import AlertLevel, ProcessingStatus


def derive_alert(file: StoredFile) -> AlertDraft:
    if file.processing_status == ProcessingStatus.FAILED:
        return AlertDraft(
            level=AlertLevel.CRITICAL,
            message="File processing failed",
        )
    if file.requires_attention:
        return AlertDraft(
            level=AlertLevel.WARNING,
            message=f"File requires attention: {file.scan_details}",
        )
    return AlertDraft(
        level=AlertLevel.INFO,
        message="File processed successfully",
    )
