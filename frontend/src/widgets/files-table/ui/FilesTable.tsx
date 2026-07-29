"use client";

import { Button, Table } from "react-bootstrap";

import { getDownloadUrl } from "@/entities/file/api/download-url";
import type { FileItem } from "@/entities/file/model/types";
import { ProcessingBadge } from "@/entities/file/ui/ProcessingBadge";
import { ScanBadge } from "@/entities/file/ui/ScanBadge";
import { formatDate, formatSize } from "@/shared/lib/format";

type Props = {
  files: FileItem[];
};

export function FilesTable({ files }: Props) {
  if (files.length === 0) {
    return (
      <div className="text-center py-4 text-secondary">
        Файлы пока не загружены
      </div>
    );
  }

  return (
    <div className="table-responsive">
      <Table hover bordered className="align-middle mb-0">
        <thead className="table-light">
          <tr>
            <th>Название</th>
            <th>Файл</th>
            <th>MIME</th>
            <th>Размер</th>
            <th>Статус</th>
            <th>Проверка</th>
            <th>Создан</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {files.map((file) => (
            <tr key={file.id}>
              <td>
                <div className="fw-semibold">{file.title}</div>
                <div className="small text-secondary">{file.id}</div>
              </td>
              <td>{file.original_name}</td>
              <td>{file.mime_type}</td>
              <td>{formatSize(file.size)}</td>
              <td>
                <ProcessingBadge status={file.processing_status} />
              </td>
              <td>
                <ScanBadge
                  status={file.scan_status}
                  details={file.scan_details}
                />
              </td>
              <td>{formatDate(file.created_at)}</td>
              <td className="text-nowrap">
                <Button
                  as="a"
                  href={getDownloadUrl(file.id)}
                  variant="outline-primary"
                  size="sm"
                >
                  Скачать
                </Button>
              </td>
            </tr>
          ))}
        </tbody>
      </Table>
    </div>
  );
}
