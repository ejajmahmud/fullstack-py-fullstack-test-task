"use client";

import { Badge } from "react-bootstrap";

import type { ProcessingStatus } from "@/entities/file/model/types";

const VARIANT: Record<ProcessingStatus, string> = {
  uploaded: "secondary",
  processing: "warning",
  processed: "success",
  failed: "danger",
};

type Props = {
  status: ProcessingStatus;
};

export function ProcessingBadge({ status }: Props) {
  return <Badge bg={VARIANT[status] ?? "secondary"}>{status}</Badge>;
}
