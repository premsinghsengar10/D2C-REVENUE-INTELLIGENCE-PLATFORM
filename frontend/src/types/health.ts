export interface DatabaseHealth {
  status: "connected" | "error";
  latency_ms: number | null;
  detail: string | null;
}

export interface HealthResponse {
  status: "ok" | "degraded";
  app_name: string;
  environment: string;
  version: string;
  database: DatabaseHealth;
  timestamp_utc: string;
}
