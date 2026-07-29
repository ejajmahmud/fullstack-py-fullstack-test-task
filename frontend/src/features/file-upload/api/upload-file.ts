import { httpPostFormData } from "@/shared/api/http";
import type { FileItem } from "@/entities/file/model/types";

export type UploadFileInput = {
  title: string;
  file: File;
  signal?: AbortSignal;
};

export function uploadFile({
  title,
  file,
  signal,
}: UploadFileInput): Promise<FileItem> {
  const formData = new FormData();
  formData.append("title", title);
  formData.append("file", file);
  return httpPostFormData<FileItem>("/files", formData, { signal });
}
