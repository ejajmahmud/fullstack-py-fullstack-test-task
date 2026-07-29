class DomainError(Exception):
    """Base class for domain-level errors."""


class FileNotFound(DomainError):
    def __init__(self, file_id: str) -> None:
        super().__init__(f"File not found: {file_id}")
        self.file_id = file_id


class StoredFileMissing(DomainError):
    def __init__(self, file_id: str) -> None:
        super().__init__(f"Stored file is missing on disk for: {file_id}")
        self.file_id = file_id


class EmptyFile(DomainError):
    def __init__(self) -> None:
        super().__init__("File is empty")


class FileTooLarge(DomainError):
    def __init__(self, max_bytes: int) -> None:
        super().__init__(f"File exceeds maximum allowed size of {max_bytes} bytes")
        self.max_bytes = max_bytes


class InvalidTitle(DomainError):
    def __init__(self, reason: str) -> None:
        super().__init__(f"Invalid title: {reason}")
        self.reason = reason
