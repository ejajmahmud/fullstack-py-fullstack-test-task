"use client";

import { FormEvent, useEffect } from "react";
import { Alert, Button, Form, Modal } from "react-bootstrap";

import { useUploadFile } from "@/features/file-upload/model/use-upload-file";

type Props = {
  show: boolean;
  onClose: () => void;
  onUploaded: () => void;
};

export function UploadFileModal({ show, onClose, onUploaded }: Props) {
  const upload = useUploadFile();

  useEffect(() => {
    if (!show) {
      upload.reset();
    }
  }, [show]);

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const result = await upload.submit();
    if (result.ok) {
      onUploaded();
      onClose();
    }
  };

  return (
    <Modal show={show} onHide={onClose} centered>
      <Form onSubmit={handleSubmit}>
        <Modal.Header closeButton>
          <Modal.Title>Добавить файл</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          {upload.error ? (
            <Alert variant="danger" className="mb-3">
              {upload.error}
            </Alert>
          ) : null}
          <Form.Group className="mb-3">
            <Form.Label>Название</Form.Label>
            <Form.Control
              value={upload.title}
              onChange={(event) => upload.setTitle(event.target.value)}
              placeholder="Например, Договор с подрядчиком"
              maxLength={255}
            />
          </Form.Group>
          <Form.Group>
            <Form.Label>Файл</Form.Label>
            <Form.Control
              type="file"
              onChange={(event) =>
                upload.setFile(
                  (event.target as HTMLInputElement).files?.[0] ?? null,
                )
              }
            />
          </Form.Group>
        </Modal.Body>
        <Modal.Footer>
          <Button
            variant="outline-secondary"
            onClick={onClose}
            disabled={upload.isSubmitting}
          >
            Отмена
          </Button>
          <Button type="submit" variant="primary" disabled={upload.isSubmitting}>
            {upload.isSubmitting ? "Загрузка..." : "Сохранить"}
          </Button>
        </Modal.Footer>
      </Form>
    </Modal>
  );
}
