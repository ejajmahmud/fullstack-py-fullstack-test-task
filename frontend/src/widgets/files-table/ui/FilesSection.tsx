"use client";

import { useImperativeHandle, forwardRef } from "react";

import { useFiles } from "@/entities/file/model/use-files";
import { SectionCard } from "@/shared/ui/SectionCard";
import { SectionState } from "@/shared/ui/SectionState";
import { FilesTable } from "@/widgets/files-table/ui/FilesTable";

export type FilesSectionHandle = {
  refresh: () => void;
  isLoading: boolean;
};

export const FilesSection = forwardRef<FilesSectionHandle>(function FilesSection(
  _props,
  ref,
) {
  const { data, isLoading, error, refresh } = useFiles();

  useImperativeHandle(ref, () => ({ refresh, isLoading }), [refresh, isLoading]);

  return (
    <SectionCard title="Файлы" count={data.length}>
      <SectionState isLoading={isLoading} error={error} onRetry={refresh}>
        <FilesTable files={data} />
      </SectionState>
    </SectionCard>
  );
});
