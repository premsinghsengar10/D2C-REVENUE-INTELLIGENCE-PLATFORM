import {
  Activity,
  AlertCircle,
  CheckCircle2,
  Database,
  FolderKanban,
  RefreshCw,
  Server,
  Sparkles,
} from "lucide-react";
import { EmptyStateCard } from "@/components/common/EmptyStateCard";
import { StatusBadge } from "@/components/common/StatusBadge";
import { useHealthQuery } from "@/hooks/useHealthQuery";
import { extractApiError } from "@/services/api";
import type { HealthResponse } from "@/types/health";

function isHealthResponse(value: unknown): value is HealthResponse {
  return (
    typeof value === "object" &&
    value !== null &&
    "status" in value &&
    "database" in value &&
    "timestamp_utc" in value
  );
}

export function DashboardPage() {
  const { data, isLoading, isFetching, isError, error, refetch } = useHealthQuery();

  const apiError = isError ? extractApiError(error) : null;
  const degradedPayload =
    apiError && isHealthResponse(apiError.payload) ? apiError.payload : null;
  const activeHealth = data ?? degradedPayload;

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h2 className="text-2xl font-bold tracking-tight text-slate-900">
            Platform Dashboard
          </h2>
          <p className="mt-1 text-sm text-slate-600">
            Evidence-first D2C intelligence. Real collected records only — no synthetic
            metrics.
          </p>
        </div>

        <button
          type="button"
          onClick={() => void refetch()}
          disabled={isFetching}
          className="inline-flex items-center gap-2 rounded-lg border border-slate-300 bg-white px-3.5 py-2 text-sm font-medium text-slate-700 shadow-sm transition-colors hover:bg-slate-50 disabled:cursor-not-allowed disabled:opacity-60"
        >
          <RefreshCw className={`h-4 w-4 ${isFetching ? "animate-spin" : ""}`} />
          <span>{isFetching ? "Checking..." : "Check System Health"}</span>
        </button>
      </div>

      {/* System & Database Health Panel */}
      <section className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 pb-4">
          <div className="flex items-center gap-2.5">
            <Server className="h-5 w-5 text-slate-700" />
            <div>
              <h3 className="text-base font-semibold text-slate-900">
                Backend &amp; PostgreSQL Connectivity
              </h3>
              <p className="text-xs text-slate-500">
                Live status from <code className="rounded bg-slate-100 px-1 py-0.5">/api/v1/health</code>
              </p>
            </div>
          </div>

          {isLoading ? (
            <StatusBadge label="Checking..." variant="neutral" />
          ) : activeHealth?.status === "ok" ? (
            <StatusBadge label="Operational" variant="success" />
          ) : activeHealth?.status === "degraded" ? (
            <StatusBadge label="Degraded (DB Unavailable)" variant="warning" />
          ) : (
            <StatusBadge label="Backend Unreachable" variant="error" />
          )}
        </div>

        {isLoading ? (
          <div className="mt-4 grid gap-4 sm:grid-cols-3">
            {[1, 2, 3].map((slot) => (
              <div
                key={slot}
                className="h-20 animate-pulse rounded-lg border border-slate-100 bg-slate-100"
              />
            ))}
          </div>
        ) : activeHealth ? (
          <div className="mt-4 grid gap-4 sm:grid-cols-3">
            <div className="rounded-lg border border-slate-200 bg-slate-50 p-4">
              <div className="flex items-center justify-between">
                <span className="text-xs font-medium uppercase tracking-wide text-slate-500">
                  FastAPI Service
                </span>
                <CheckCircle2 className="h-4 w-4 text-emerald-600" />
              </div>
              <p className="mt-2 text-lg font-semibold text-slate-900">
                v{activeHealth.version}
              </p>
              <p className="mt-0.5 text-xs text-slate-500">
                Environment: {activeHealth.environment}
              </p>
            </div>

            <div className="rounded-lg border border-slate-200 bg-slate-50 p-4">
              <div className="flex items-center justify-between">
                <span className="text-xs font-medium uppercase tracking-wide text-slate-500">
                  PostgreSQL
                </span>
                <Database
                  className={`h-4 w-4 ${
                    activeHealth.database.status === "connected"
                      ? "text-emerald-600"
                      : "text-rose-600"
                  }`}
                />
              </div>
              <p className="mt-2 text-lg font-semibold capitalize text-slate-900">
                {activeHealth.database.status}
              </p>
              <p className="mt-0.5 text-xs text-slate-500">
                {activeHealth.database.latency_ms !== null
                  ? `Ping latency: ${activeHealth.database.latency_ms} ms`
                  : activeHealth.database.detail || "Unable to reach database"}
              </p>
            </div>

            <div className="rounded-lg border border-slate-200 bg-slate-50 p-4">
              <div className="flex items-center justify-between">
                <span className="text-xs font-medium uppercase tracking-wide text-slate-500">
                  Last Verified (UTC)
                </span>
                <Activity className="h-4 w-4 text-slate-500" />
              </div>
              <p className="mt-2 text-sm font-semibold text-slate-900">
                {new Date(activeHealth.timestamp_utc).toISOString().replace("T", " ").slice(0, 19)} UTC
              </p>
              <p className="mt-0.5 text-xs text-slate-500">
                {activeHealth.app_name}
              </p>
            </div>
          </div>
        ) : (
          <div className="mt-4 flex items-start gap-3 rounded-lg border border-rose-200 bg-rose-50 p-4 text-sm text-rose-800">
            <AlertCircle className="mt-0.5 h-5 w-5 shrink-0 text-rose-600" />
            <div>
              <p className="font-semibold">Unable to reach FastAPI backend</p>
              <p className="mt-1 text-xs text-rose-700">
                {apiError?.message ?? "Ensure Uvicorn is running on port 8000."}
              </p>
            </div>
          </div>
        )}
      </section>

      {/* Honest Empty States for Future Phases */}
      <section className="grid gap-4 md:grid-cols-3">
        <EmptyStateCard
          icon={FolderKanban}
          title="No research projects yet"
          description="Research project creation and competitor tracking will connect to PostgreSQL once Phase 2 begins."
          phaseNote="Planned: Phase 2"
        />
        <EmptyStateCard
          icon={Activity}
          title="No collection jobs queued"
          description="Background worker execution for Google PageSpeed Insights and public collectors is not active yet."
          phaseNote="Planned: Phase 2–3"
        />
        <EmptyStateCard
          icon={Sparkles}
          title="No AI insights generated"
          description="Evidence-linked Ollama insights appear only after real source records are collected and persisted."
          phaseNote="Planned: Phase 5"
        />
      </section>
    </div>
  );
}
