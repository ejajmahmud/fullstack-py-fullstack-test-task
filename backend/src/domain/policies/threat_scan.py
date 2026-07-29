from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

from src.domain.entities import ScanResult
from src.domain.enums import ScanStatus


_PDF_OK_MIMES = frozenset({"application/pdf", "application/octet-stream"})


def evaluate(
    *,
    original_name: str,
    size: int,
    mime_type: str,
    suspicious_extensions: Iterable[str],
    suspicious_size_bytes: int,
) -> ScanResult:
    reasons: list[str] = []
    extension = Path(original_name).suffix.lower()

    if extension in set(suspicious_extensions):
        reasons.append(f"suspicious extension {extension}")

    if size > suspicious_size_bytes:
        reasons.append(f"file is larger than {suspicious_size_bytes // (1024 * 1024)} MB")

    if extension == ".pdf" and mime_type not in _PDF_OK_MIMES:
        reasons.append("pdf extension does not match mime type")

    if reasons:
        return ScanResult(
            status=ScanStatus.SUSPICIOUS,
            details=", ".join(reasons),
            requires_attention=True,
            reasons=reasons,
        )

    return ScanResult(
        status=ScanStatus.CLEAN,
        details="no threats found",
        requires_attention=False,
        reasons=[],
    )
