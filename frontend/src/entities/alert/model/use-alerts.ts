"use client";

import { useResource } from "@/shared/lib/use-resource";
import { listAlerts } from "@/entities/alert/api/list-alerts";
import type { AlertItem } from "@/entities/alert/model/types";

const EMPTY: AlertItem[] = [];

export function useAlerts() {
  return useResource<AlertItem[]>((signal) => listAlerts(signal), EMPTY);
}
