"use client";

import { useCallback, useEffect, useRef, useState } from "react";

type Loader<T> = (signal: AbortSignal) => Promise<T>;

type ResourceState<T> = {
  data: T;
  isLoading: boolean;
  error: string | null;
  refresh: () => void;
};

function isAbortError(error: unknown): boolean {
  return (
    typeof error === "object" &&
    error !== null &&
    "name" in error &&
    (error as { name: string }).name === "AbortError"
  );
}

/**
 * Manages an async resource with safe cancellation: every refresh aborts the
 * previous in-flight request, and a stale response is dropped on unmount.
 * Eliminates race conditions and "setState after unmount" warnings.
 */
export function useResource<T>(
  loader: Loader<T>,
  initial: T,
): ResourceState<T> {
  const [data, setData] = useState<T>(initial);
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [tick, setTick] = useState<number>(0);

  const loaderRef = useRef(loader);
  loaderRef.current = loader;

  useEffect(() => {
    const controller = new AbortController();
    let cancelled = false;

    setIsLoading(true);
    setError(null);

    loaderRef
      .current(controller.signal)
      .then((value) => {
        if (cancelled) return;
        setData(value);
      })
      .catch((err: unknown) => {
        if (cancelled || isAbortError(err)) return;
        setError(err instanceof Error ? err.message : "Произошла ошибка");
      })
      .finally(() => {
        if (cancelled) return;
        setIsLoading(false);
      });

    return () => {
      cancelled = true;
      controller.abort();
    };
  }, [tick]);

  const refresh = useCallback(() => setTick((t) => t + 1), []);

  return { data, isLoading, error, refresh };
}
