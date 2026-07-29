from __future__ import annotations

from collections.abc import AsyncIterator

from fastapi import APIRouter, Depends, File, Form, Query, UploadFile
from fastapi.responses import FileResponse, Response

from src.api.dependencies import (
    get_delete_file_use_case,
    get_download_file_use_case,
    get_get_file_use_case,
    get_list_files_use_case,
    get_update_file_title_use_case,
    get_upload_file_use_case,
)
from src.api.schemas.files import FileItem, FileUpdate
from src.application.use_cases.delete_file import DeleteFileUseCase
from src.application.use_cases.download_file import DownloadFileUseCase
from src.application.use_cases.get_file import GetFileUseCase
from src.application.use_cases.list_files import ListFilesUseCase
from src.application.use_cases.update_file_title import UpdateFileTitleUseCase
from src.application.use_cases.upload_file import UploadFileUseCase
from src.core.config import Settings, get_settings


router = APIRouter()


@router.get("/files", response_model=list[FileItem])
async def list_files_view(
    limit: int | None = Query(default=None, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
    use_case: ListFilesUseCase = Depends(get_list_files_use_case),
) -> list[FileItem]:
    files = await use_case.execute(limit=limit, offset=offset)
    return [FileItem.from_domain(f) for f in files]


@router.post("/files", response_model=FileItem, status_code=201)
async def create_file_view(
    title: str = Form(...),
    file: UploadFile = File(...),
    use_case: UploadFileUseCase = Depends(get_upload_file_use_case),
    settings: Settings = Depends(get_settings),
) -> FileItem:
    chunks = _stream_upload(file, chunk_size=settings.UPLOAD_CHUNK_BYTES)
    created = await use_case.execute(
        raw_title=title,
        original_name=file.filename,
        mime_type=file.content_type,
        chunks=chunks,
    )
    return FileItem.from_domain(created)


@router.get("/files/{file_id}", response_model=FileItem)
async def get_file_view(
    file_id: str,
    use_case: GetFileUseCase = Depends(get_get_file_use_case),
) -> FileItem:
    file = await use_case.execute(file_id)
    return FileItem.from_domain(file)


@router.patch("/files/{file_id}", response_model=FileItem)
async def update_file_view(
    file_id: str,
    payload: FileUpdate,
    use_case: UpdateFileTitleUseCase = Depends(get_update_file_title_use_case),
) -> FileItem:
    updated = await use_case.execute(file_id=file_id, raw_title=payload.title)
    return FileItem.from_domain(updated)


@router.get("/files/{file_id}/download")
async def download_file_view(
    file_id: str,
    use_case: DownloadFileUseCase = Depends(get_download_file_use_case),
) -> FileResponse:
    info = await use_case.execute(file_id)
    return FileResponse(
        path=info.path,
        media_type=info.file.mime_type,
        filename=info.file.original_name,
    )


@router.delete("/files/{file_id}", status_code=204, response_class=Response)
async def delete_file_view(
    file_id: str,
    use_case: DeleteFileUseCase = Depends(get_delete_file_use_case),
) -> Response:
    await use_case.execute(file_id)
    return Response(status_code=204)


async def _stream_upload(upload: UploadFile, *, chunk_size: int) -> AsyncIterator[bytes]:
    while True:
        chunk = await upload.read(chunk_size)
        if not chunk:
            break
        yield chunk
