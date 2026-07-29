"use client";

import { useResource } from "@/shared/lib/use-resource";
import { listFiles } from "@/entities/file/api/list-files";
import type { FileItem } from "@/entities/file/model/types";

const EMPTY: FileItem[] = [];

export function useFiles() {
  return useResource<FileItem[]>((signal) => listFiles(signal), EMPTY);
}
