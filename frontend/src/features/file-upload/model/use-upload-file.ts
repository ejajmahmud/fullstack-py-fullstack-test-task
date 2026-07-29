"use client";

import { useCallback, useEffect, useRef, useState } from "react";

import { uploadFile } from "@/features/file-upload/api/upload-file";
import { MAX_UPLOAD_BYTES } from "@/features/file-upload/model/constants";

type Result =
  | { ok: true }
  | { ok: false; error: string };

type State = {
  title: string;
  file: File | null;
  isSubmitting: boolean;
  error: string | null;
};

type Api = State & {
  setTitle: (value: string) => void;
  setFile: (file: File | null) => void;
  reset: () => void;
  submit: () => Promise<Result>;
};

const INITIAL: State = {
  title: "",
  file: null,
  isSubmitting: false,
  error: null,
};

function validate(title: string, file: File | null): string | null {
  if (!title.trim()) {
    return "Укажите название";
  }
  if (!file) {
    return "Выберите файл";
  }
  if (file.size === 0) {
    return "Файл пустой";
  }
  if (file.size > MAX_UPLOAD_BYTES) {
    const limitMb = Math.floor(MAX_UPLOAD_BYTES / (1024 * 1024));
    return `Файл превышает лимит ${limitMb} МБ`;
  }
  return null;
}

export function useUploadFile(): Api {
  const [state, setState] = useState<State>(INITIAL);
  const controllerRef = useRef<AbortController | null>(null);

  useEffect(() => {
    return () => controllerRef.current?.abort();
  }, []);

  const setTitle = useCallback(
    (value: string) =>
      setState((prev) => ({ ...prev, title: value, error: null })),
    [],
  );

  const setFile = useCallback(
    (file: File | null) =>
      setState((prev) => ({ ...prev, file, error: null })),
    [],
  );

  const reset = useCallback(() => {
    controllerRef.current?.abort();
    controllerRef.current = null;
    setState(INITIAL);
  }, []);

  const submit = useCallback(async (): Promise<Result> => {
    const validationError = validate(state.title, state.file);
    if (validationError) {
      setState((prev) => ({ ...prev, error: validationError }));
      return { ok: false, error: validationError };
    }
    const file = state.file as File;

    controllerRef.current?.abort();
    const controller = new AbortController();
    controllerRef.current = controller;

    setState((prev) => ({ ...prev, isSubmitting: true, error: null }));
    try {
      await uploadFile({
        title: state.title.trim(),
        file,
        signal: controller.signal,
      });
      setState(INITIAL);
      return { ok: true };
    } catch (err: unknown) {
      if (controller.signal.aborted) {
        return { ok: false, error: "Загрузка отменена" };
      }
      const message =
        err instanceof Error ? err.message : "Не удалось загрузить файл";
      setState((prev) => ({ ...prev, isSubmitting: false, error: message }));
      return { ok: false, error: message };
    }
  }, [state.title, state.file]);

  return {
    ...state,
    setTitle,
    setFile,
    reset,
    submit,
  };
}
