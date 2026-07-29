import { httpGet } from "@/shared/api/http";
import type { FileItem } from "@/entities/file/model/types";

export function listFiles(signal?: AbortSignal): Promise<FileItem[]> {
  return httpGet<FileItem[]>("/files", { signal });
}
