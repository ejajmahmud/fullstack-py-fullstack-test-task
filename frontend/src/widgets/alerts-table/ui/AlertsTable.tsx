"use client";

import { Table } from "react-bootstrap";

import type { AlertItem } from "@/entities/alert/model/types";
import { LevelBadge } from "@/entities/alert/ui/LevelBadge";
import { formatDate } from "@/shared/lib/format";

type Props = {
  alerts: AlertItem[];
};

export function AlertsTable({ alerts }: Props) {
  if (alerts.length === 0) {
    return (
      <div className="text-center py-4 text-secondary">Алертов пока нет</div>
    );
  }

  return (
    <div className="table-responsive">
      <Table hover bordered className="align-middle mb-0">
        <thead className="table-light">
          <tr>
            <th>ID</th>
            <th>File ID</th>
            <th>Уровень</th>
            <th>Сообщение</th>
            <th>Создан</th>
          </tr>
        </thead>
        <tbody>
          {alerts.map((item) => (
            <tr key={item.id}>
              <td>{item.id}</td>
              <td className="small">{item.file_id}</td>
              <td>
                <LevelBadge level={item.level} />
              </td>
              <td>{item.message}</td>
              <td>{formatDate(item.created_at)}</td>
            </tr>
          ))}
        </tbody>
      </Table>
    </div>
  );
}
