"use client";

import { Badge } from "react-bootstrap";

import type { AlertLevel } from "@/entities/alert/model/types";

const VARIANT: Record<AlertLevel, string> = {
  info: "success",
  warning: "warning",
  critical: "danger",
};

type Props = {
  level: AlertLevel;
};

export function LevelBadge({ level }: Props) {
  return <Badge bg={VARIANT[level] ?? "secondary"}>{level}</Badge>;
}
