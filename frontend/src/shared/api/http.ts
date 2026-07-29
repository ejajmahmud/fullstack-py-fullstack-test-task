import { API_BASE_URL } from "@/shared/config/env";

export class HttpError extends Error {
  readonly status: number;

  constructor(status: number, message: string) {
    super(message);
    this.name = "HttpError";
    this.status = status;
  }
}

export type RequestOptions = {
  signal?: AbortSignal;
  headers?: HeadersInit;
};

function buildUrl(path: string): string {
  if (path.startsWith("http://") || path.startsWith("https://")) {
    return path;
  }
  const base = API_BASE_URL.endsWith("/")
    ? API_BASE_URL.slice(0, -1)
    : API_BASE_URL;
  const suffix = path.startsWith("/") ? path : `/${path}`;
  return `${base}${suffix}`;
}

async function parseError(response: Response): Promise<string> {
  try {
    const data = (await response.json()) as { detail?: string } | undefined;
    if (data && typeof data.detail === "string") {
      return data.detail;
    }
  } catch {
    /* fall through */
  }
  return `Request failed with status ${response.status}`;
}

export async function httpGet<T>(
  path: string,
  options: RequestOptions = {},
): Promise<T> {
  const response = await fetch(buildUrl(path), {
    method: "GET",
    cache: "no-store",
    signal: options.signal,
    headers: options.headers,
  });
  if (!response.ok) {
    throw new HttpError(response.status, await parseError(response));
  }
  return (await response.json()) as T;
}

export async function httpPostFormData<T>(
  path: string,
  formData: FormData,
  options: RequestOptions = {},
): Promise<T> {
  const response = await fetch(buildUrl(path), {
    method: "POST",
    body: formData,
    signal: options.signal,
    headers: options.headers,
  });
  if (!response.ok) {
    throw new HttpError(response.status, await parseError(response));
  }
  return (await response.json()) as T;
}

export function buildAbsoluteUrl(path: string): string {
  return buildUrl(path);
}
