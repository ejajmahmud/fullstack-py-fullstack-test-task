from __future__ import annotations

from src.domain.entities import Alert, StoredFile
from src.domain.enums import AlertLevel, ProcessingStatus, ScanStatus
from src.infrastructure.db.models import AlertORM, StoredFileORM


def stored_file_to_domain(orm: StoredFileORM) -> StoredFile:
    return StoredFile(
        id=orm.id,
        title=orm.title,
        original_name=orm.original_name,
        stored_name=orm.stored_name,
        mime_type=orm.mime_type,
        size=orm.size,
        processing_status=ProcessingStatus(orm.processing_status),
        scan_status=ScanStatus(orm.scan_status) if orm.scan_status else None,
        scan_details=orm.scan_details,
        metadata_json=orm.metadata_json,
        requires_attention=orm.requires_attention,
        created_at=orm.created_at,
        updated_at=orm.updated_at,
    )


def stored_file_to_orm(entity: StoredFile) -> StoredFileORM:
    return StoredFileORM(
        id=entity.id,
        title=entity.title,
        original_name=entity.original_name,
        stored_name=entity.stored_name,
        mime_type=entity.mime_type,
        size=entity.size,
        processing_status=entity.processing_status.value,
        scan_status=entity.scan_status.value if entity.scan_status else None,
        scan_details=entity.scan_details,
        metadata_json=entity.metadata_json,
        requires_attention=entity.requires_attention,
    )


def apply_to_orm(entity: StoredFile, orm: StoredFileORM) -> None:
    orm.title = entity.title
    orm.processing_status = entity.processing_status.value
    orm.scan_status = entity.scan_status.value if entity.scan_status else None
    orm.scan_details = entity.scan_details
    orm.metadata_json = entity.metadata_json
    orm.requires_attention = entity.requires_attention


def alert_to_domain(orm: AlertORM) -> Alert:
    return Alert(
        id=orm.id,
        file_id=orm.file_id,
        level=AlertLevel(orm.level),
        message=orm.message,
        created_at=orm.created_at,
    )


def alert_to_orm(entity: Alert) -> AlertORM:
    return AlertORM(
        file_id=entity.file_id,
        level=entity.level.value,
        message=entity.message,
    )
