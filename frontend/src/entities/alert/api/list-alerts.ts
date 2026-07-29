import { httpGet } from "@/shared/api/http";
import type { AlertItem } from "@/entities/alert/model/types";

export function listAlerts(signal?: AbortSignal): Promise<AlertItem[]> {
  return httpGet<AlertItem[]>("/alerts", { signal });
}
