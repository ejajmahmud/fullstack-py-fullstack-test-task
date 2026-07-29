"use client";

import { Badge } from "react-bootstrap";

import type { ScanStatus } from "@/entities/file/model/types";

const VARIANT: Record<NonNullable<ScanStatus>, string> = {
  clean: "success",
  suspicious: "warning",
  failed: "danger",
};

type Props = {
  status: ScanStatus | null;
  details: string | null;
};

export function ScanBadge({ status, details }: Props) {
  const variant = status ? VARIANT[status] : "secondary";
  const label = status ?? "pending";
  const detailText = details ?? "Ожидает обработки";
  return (
    <div className="d-flex flex-column gap-1">
      <Badge bg={variant}>{label}</Badge>
      <span className="small text-secondary">{detailText}</span>
    </div>
  );
}
