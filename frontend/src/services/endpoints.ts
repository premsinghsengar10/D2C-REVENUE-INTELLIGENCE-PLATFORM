import { apiClient } from "@/services/api";
import type { HealthResponse } from "@/types/health";

export async function fetchHealth(): Promise<HealthResponse> {
  const response = await apiClient.get<HealthResponse>("/api/v1/health");
  return response.data;
}
