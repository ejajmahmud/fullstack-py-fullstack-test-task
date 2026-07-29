"use client";

import { Alert, Spinner } from "react-bootstrap";

type Props = {
  isLoading: boolean;
  error: string | null;
  onRetry?: () => void;
  children: React.ReactNode;
};

export function SectionState({ isLoading, error, onRetry, children }: Props) {
  if (isLoading) {
    return (
      <div className="d-flex justify-content-center py-5">
        <Spinner animation="border" />
      </div>
    );
  }
  if (error) {
    return (
      <Alert variant="danger" className="mb-0">
        <div className="d-flex justify-content-between align-items-center gap-3 flex-wrap">
          <span>{error}</span>
          {onRetry ? (
            <button
              type="button"
              className="btn btn-outline-danger btn-sm"
              onClick={onRetry}
            >
              Повторить
            </button>
          ) : null}
        </div>
      </Alert>
    );
  }
  return <>{children}</>;
}
