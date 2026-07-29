from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel

from src.domain.entities import Alert


class AlertItem(BaseModel):
    id: int
    file_id: str
    level: str
    message: str
    created_at: datetime

    @classmethod
    def from_domain(cls, alert: Alert) -> "AlertItem":
        return cls(
            id=alert.id,
            file_id=alert.file_id,
            level=alert.level.value,
            message=alert.message,
            created_at=alert.created_at,
        )
