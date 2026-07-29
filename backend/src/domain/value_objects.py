from __future__ import annotations

from dataclasses import dataclass

from src.domain.errors import InvalidTitle


_TITLE_MIN_LEN = 1
_TITLE_MAX_LEN = 255


@dataclass(frozen=True, slots=True)
class FileTitle:
    value: str

    @classmethod
    def create(cls, raw: str | None) -> "FileTitle":
        if raw is None:
            raise InvalidTitle("must not be empty")
        cleaned = raw.strip()
        if len(cleaned) < _TITLE_MIN_LEN:
            raise InvalidTitle("must not be empty")
        if len(cleaned) > _TITLE_MAX_LEN:
            raise InvalidTitle(f"must be at most {_TITLE_MAX_LEN} characters")
        return cls(cleaned)

    def __str__(self) -> str:
        return self.value
