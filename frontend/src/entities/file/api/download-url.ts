import { buildAbsoluteUrl } from "@/shared/api/http";

export function getDownloadUrl(fileId: string): string {
  return buildAbsoluteUrl(`/files/${encodeURIComponent(fileId)}/download`);
}
