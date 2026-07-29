from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette import status

from src.domain.errors import (
    DomainError,
    EmptyFile,
    FileNotFound,
    FileTooLarge,
    InvalidTitle,
    StoredFileMissing,
)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(FileNotFound)
    async def _file_not_found(_: Request, exc: FileNotFound) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": "File not found"},
        )

    @app.exception_handler(StoredFileMissing)
    async def _stored_file_missing(_: Request, exc: StoredFileMissing) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": "Stored file not found"},
        )

    @app.exception_handler(EmptyFile)
    async def _empty_file(_: Request, exc: EmptyFile) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"detail": "File is empty"},
        )

    @app.exception_handler(InvalidTitle)
    async def _invalid_title(_: Request, exc: InvalidTitle) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"detail": str(exc)},
        )

    @app.exception_handler(FileTooLarge)
    async def _file_too_large(_: Request, exc: FileTooLarge) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            content={"detail": str(exc)},
        )

    @app.exception_handler(DomainError)
    async def _domain_error(_: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"detail": str(exc)},
        )
