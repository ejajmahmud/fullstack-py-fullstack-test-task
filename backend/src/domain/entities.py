from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from src.domain.enums import AlertLevel, ProcessingStatus, ScanStatus


@dataclass(slots=True)
class StoredFile:
    id: str
    title: str
    original_name: str
    stored_name: str
    mime_type: str
    size: int
    processing_status: ProcessingStatus = ProcessingStatus.UPLOADED
    scan_status: ScanStatus | None = None
    scan_details: str | None = None
    metadata_json: dict[str, Any] | None = None
    requires_attention: bool = False
    created_at: datetime | None = None
    updated_at: datetime | None = None


@dataclass(slots=True)
class Alert:
    file_id: str
    level: AlertLevel
    message: str
    id: int | None = None
    created_at: datetime | None = None


@dataclass(slots=True)
class FileMetadata:
    extension: str
    size_bytes: int
    mime_type: str
    line_count: int | None = None
    char_count: int | None = None
    approx_page_count: int | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "extension": self.extension,
            "size_bytes": self.size_bytes,
            "mime_type": self.mime_type,
        }
        if self.line_count is not None:
            data["line_count"] = self.line_count
        if self.char_count is not None:
            data["char_count"] = self.char_count
        if self.approx_page_count is not None:
            data["approx_page_count"] = self.approx_page_count
        return data


@dataclass(slots=True)
class ScanResult:
    status: ScanStatus
    details: str
    requires_attention: bool
    reasons: list[str] = field(default_factory=list)


@dataclass(slots=True)
class AlertDraft:
    level: AlertLevel
    message: str
