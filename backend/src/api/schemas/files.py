from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field

from src.domain.entities import StoredFile


class FileItem(BaseModel):
    id: str
    title: str
    original_name: str
    mime_type: str
    size: int
    processing_status: str
    scan_status: str | None
    scan_details: str | None
    metadata_json: dict | None
    requires_attention: bool
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_domain(cls, file: StoredFile) -> "FileItem":
        return cls(
            id=file.id,
            title=file.title,
            original_name=file.original_name,
            mime_type=file.mime_type,
            size=file.size,
            processing_status=file.processing_status.value,
            scan_status=file.scan_status.value if file.scan_status else None,
            scan_details=file.scan_details,
            metadata_json=file.metadata_json,
            requires_attention=file.requires_attention,
            created_at=file.created_at,
            updated_at=file.updated_at,
        )


class FileUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
