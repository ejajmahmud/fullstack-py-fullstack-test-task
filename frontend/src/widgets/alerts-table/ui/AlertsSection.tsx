"use client";

import { forwardRef, useImperativeHandle } from "react";

import { useAlerts } from "@/entities/alert/model/use-alerts";
import { SectionCard } from "@/shared/ui/SectionCard";
import { SectionState } from "@/shared/ui/SectionState";
import { AlertsTable } from "@/widgets/alerts-table/ui/AlertsTable";

export type AlertsSectionHandle = {
  refresh: () => void;
  isLoading: boolean;
};

export const AlertsSection = forwardRef<AlertsSectionHandle>(
  function AlertsSection(_props, ref) {
    const { data, isLoading, error, refresh } = useAlerts();

    useImperativeHandle(ref, () => ({ refresh, isLoading }), [
      refresh,
      isLoading,
    ]);

    return (
      <SectionCard title="Алерты" count={data.length}>
        <SectionState isLoading={isLoading} error={error} onRetry={refresh}>
          <AlertsTable alerts={data} />
        </SectionState>
      </SectionCard>
    );
  },
);
