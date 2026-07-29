"use client";

import { useCallback, useRef, useState } from "react";
import { Button, Card, Col, Container, Row } from "react-bootstrap";

import { RefreshButton } from "@/features/data-refresh/ui/RefreshButton";
import { UploadFileModal } from "@/features/file-upload/ui/UploadFileModal";
import {
  AlertsSection,
  type AlertsSectionHandle,
} from "@/widgets/alerts-table/ui/AlertsSection";
import {
  FilesSection,
  type FilesSectionHandle,
} from "@/widgets/files-table/ui/FilesSection";

export default function Page() {
  const filesRef = useRef<FilesSectionHandle>(null);
  const alertsRef = useRef<AlertsSectionHandle>(null);
  const [showUpload, setShowUpload] = useState(false);
  const [isRefreshing, setIsRefreshing] = useState(false);

  const refreshAll = useCallback(() => {
    setIsRefreshing(true);
    filesRef.current?.refresh();
    alertsRef.current?.refresh();
    queueMicrotask(() => setIsRefreshing(false));
  }, []);

  return (
    <Container fluid className="py-4 px-4 bg-light min-vh-100">
      <Row className="justify-content-center">
        <Col xxl={10} xl={11}>
          <Card className="shadow-sm border-0 mb-4">
            <Card.Body className="p-4">
              <div className="d-flex justify-content-between align-items-start gap-3 flex-wrap">
                <div>
                  <h1 className="h3 mb-2">Управление файлами</h1>
                  <p className="text-secondary mb-0">
                    Загрузка файлов, просмотр статусов обработки и ленты алертов.
                  </p>
                </div>
                <div className="d-flex gap-2">
                  <RefreshButton onClick={refreshAll} isLoading={isRefreshing} />
                  <Button variant="primary" onClick={() => setShowUpload(true)}>
                    Добавить файл
                  </Button>
                </div>
              </div>
            </Card.Body>
          </Card>

          <FilesSection ref={filesRef} />
          <AlertsSection ref={alertsRef} />
        </Col>
      </Row>

      <UploadFileModal
        show={showUpload}
        onClose={() => setShowUpload(false)}
        onUploaded={refreshAll}
      />
    </Container>
  );
}
