# Project Changelog and Decision Log

This file records actual project changes. Keep entries chronological, newest first. Do not claim planned work as completed work.

## 2026-12-13 — Phase 1 Foundation scaffold and verification (pending local PostgreSQL)

**Status:** Partially implemented (backend + frontend + migration script verified; live PostgreSQL connection and live `alembic upgrade head` pending PostgreSQL/Docker setup on host)

**Summary:**
- Created root repository environment configuration (`.gitignore`, `.env.example`, `docker-compose.yml`, `README.md`).
- Implemented modular-monolith FastAPI backend (`backend/`) following `Router -> Schema -> Service -> Repository -> Model/Database` layering with `/health` and `/api/v1/health` endpoints.
- Added core SQLAlchemy models and initial Alembic migration (`0001_initial_core_schema`) for `users`, `workspaces`, `workspace_members`, `research_projects`, `competitors`, `project_competitors`, `data_sources`, `collection_jobs`, and `source_records` with UUID primary keys, UTC timestamps, indexes, and `JSONB` payloads.
- Implemented React + TypeScript + Vite + Tailwind CSS + TanStack Query + Axios frontend (`frontend/`) with 12-route SaaS navigation shell and live `/api/v1/health` connectivity panel on the Dashboard (honest empty states, zero synthetic metrics).

**Files changed:**
- `.gitignore`, `.env.example`, `docker-compose.yml`, `README.md` — environment, container, and setup configuration.
- `backend/requirements.txt`, `backend/pyproject.toml`, `backend/alembic.ini` — Python dependencies and tool configuration.
- `backend/app/main.py`, `backend/app/core/*`, `backend/app/database/*`, `backend/app/models/*`, `backend/app/schemas/*`, `backend/app/repositories/*`, `backend/app/services/*`, `backend/app/api/v1/*` — FastAPI foundation and core ORM models.
- `backend/migrations/env.py`, `backend/migrations/script.py.mako`, `backend/migrations/versions/0001_initial_core_schema.py` — Alembic configuration and initial schema migration.
- `backend/tests/test_config.py`, `backend/tests/test_health.py` — unit tests for configuration and health service/routes.
- `frontend/package.json`, `frontend/vite.config.ts`, `frontend/tailwind.config.js`, `frontend/postcss.config.js`, `frontend/tsconfig*.json`, `frontend/index.html`, `frontend/src/*` — React + TypeScript + Vite + Tailwind frontend.

**Database/API changes:**
- Added Alembic migration `0001_initial_core_schema` defining 9 core tables (`users`, `workspaces`, `workspace_members`, `research_projects`, `competitors`, `project_competitors`, `data_sources`, `collection_jobs`, `source_records`).
- Added `GET /health` and `GET /api/v1/health` returning `HealthResponse` (HTTP 200 when DB connected, HTTP 503 when DB unavailable).

**Data sources / AI changes:**
- None (no collectors or LLM providers added in Phase 1).

**Tests run:**
- `backend\.venv\Scripts\python.exe -m pytest -v`: `5 passed in 1.73s` (`test_config.py` and `test_health.py` with stubbed `HealthRepository`).
- `backend\.venv\Scripts\python.exe -m alembic upgrade head --sql`: exited 0; generated valid PostgreSQL DDL for all 9 core tables.
- `frontend`: `npm.cmd run build` (`tsc -b && vite build`): exited 0; built production bundle in 6.86s.
- Live PostgreSQL connection and live `alembic upgrade head`: **Not run** (no `docker` or `psql`/PostgreSQL installed on host yet).

**Known issues / limitations:**
- Neither Docker nor PostgreSQL is currently installed on the Windows host, so live DB connectivity and online migrations are not yet verified.
- Windows Application Control blocked `psycopg_binary`'s bundled `libpq.dll` when loading `psycopg` binary implementation, and blocked `.venv\Scripts\alembic.exe` (workaround: invoke `python -m alembic`; for DB driver, either install official signed PostgreSQL or switch to pure-Python `pg8000` if WDAC continues blocking `psycopg_binary`).
- Frontend `recharts` and `shadcn/ui` CLI components are deferred until Phase 2 when real audit data is available to render.

**Decisions made:**
- Kept planning docs in `implementation/` intact and linked them from root `README.md`.
- Made SQLAlchemy engine creation lazy (`get_engine()` in `session.py`) so unit tests and OpenAPI inspection do not fail when DB drivers are unavailable.
- Configured Vite `/api` and `/health` dev proxies to `http://127.0.0.1:8000` alongside `VITE_API_BASE_URL` support.

**Next step:**
- Install/start PostgreSQL (or Docker Desktop), verify `python -m alembic upgrade head`, run Uvicorn + Vite simultaneously, verify live `/api/v1/health` green status in React, and then begin Phase 2 (PageSpeed Insights).

---

## 2026-12-13 — Initial planning baseline (documentation only)

**Status:** No application code has been confirmed as implemented. This entry records the decisions and plans established during product/architecture discussion.

### Product direction
- Independent personal D2C Revenue Intelligence Platform.
- Public internet intelligence first; future private business intelligence only through explicit authorised integrations.
- Use real data and preserve source provenance.
- Use an existing pretrained model; no custom foundation-model training.
- Keep initial development local-first and open-source/free where practical.
- Do not include employer/client/brand-specific data or examples.

### Architecture baseline
- React + TypeScript + Vite frontend.
- FastAPI + Python backend.
- PostgreSQL + SQLAlchemy + Alembic.
- Python background worker; PostgreSQL-backed job queue initially.
- Ollama as the initial local AI inference option, behind a replaceable provider interface.
- Python/Pandas/SQL for deterministic analytics.
- Playwright for browser testing; HTTPX for API/data collection.
- Modular monolith, not microservices.

### Initial sources discussed
- Meta Ad Library (public interface/manual workflow initially; do not assume worldwide commercial API access).
- Google Ads Transparency Center.
- TikTok Creative Center.
- YouTube Data API.
- Google Trends (relative index; API access may be limited).
- Google PageSpeed Insights API.
- Permitted public websites/product pages/reviews.
- Common Crawl and SEC EDGAR for appropriate historical/financial research.

### Initial implementation target
- First vertical slice: research project -> PageSpeed audit job -> worker collects genuine result -> raw and normalised PostgreSQL records -> React displays actual audit -> Ollama explanation added afterwards.

### Files created
- `docs/IMPLEMENTATION_SPEC.md`
- `PROJECT_CONTEXT.md`
- `AGENTS.md`
- `CHANGELOG.md`

### Tests
- Not applicable; documentation pack only. No application tests have been run.

---

## Entry template — copy for each meaningful change

### YYYY-MM-DD — Short change title

**Status:** Implemented / Partially implemented / Reverted / Planned

**Summary:**
- What changed and why.

**Files changed:**
- `path/to/file` — description.

**Database/API changes:**
- Migrations, tables, endpoints or contracts changed; write `None` if none.

**Data sources / AI changes:**
- Sources, collection method, model/provider, prompt version and provenance changes; write `None` if none.

**Tests run:**
- Exact commands and actual pass/fail results. Write `Not run` when not run.

**Known issues / limitations:**
- Outstanding problems, access restrictions or assumptions.

**Decisions made:**
- New or changed architectural/product decisions.

**Next step:**
- One concrete next task.
