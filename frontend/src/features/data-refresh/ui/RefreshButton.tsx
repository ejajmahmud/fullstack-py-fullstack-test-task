"use client";

import { Button, Spinner } from "react-bootstrap";

type Props = {
  onClick: () => void;
  isLoading: boolean;
};

export function RefreshButton({ onClick, isLoading }: Props) {
  return (
    <Button
      variant="outline-secondary"
      onClick={onClick}
      disabled={isLoading}
      className="d-inline-flex align-items-center gap-2"
    >
      {isLoading ? <Spinner animation="border" size="sm" /> : null}
      Обновить
    </Button>
  );
}
