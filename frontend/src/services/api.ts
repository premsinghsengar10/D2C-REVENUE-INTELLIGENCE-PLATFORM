import axios, { AxiosError } from "axios";

const configuredBaseUrl = import.meta.env.VITE_API_BASE_URL?.trim();

export const apiClient = axios.create({
  baseURL: configuredBaseUrl || "",
  timeout: 10000,
  headers: {
    "Content-Type": "application/json",
  },
});

export interface ApiErrorInfo {
  message: string;
  statusCode?: number;
  payload?: unknown;
}

export function extractApiError(error: unknown): ApiErrorInfo {
  if (error instanceof AxiosError) {
    const statusCode = error.response?.status;
    const payload = error.response?.data;
    const detail =
      typeof payload === "object" &&
      payload !== null &&
      "detail" in payload &&
      typeof (payload as { detail: unknown }).detail === "string"
        ? (payload as { detail: string }).detail
        : undefined;

    return {
      message: detail || error.message || "Request to backend API failed.",
      statusCode,
      payload,
    };
  }

  if (error instanceof Error) {
    return { message: error.message };
  }

  return { message: "An unknown error occurred." };
}
