# D2C Revenue Intelligence Platform

An independent, local-first AI-powered D2C Revenue Intelligence Platform built around genuine public internet data, strict source provenance, deterministic Python analytics, and existing pretrained models.

## Documentation

Primary project documentation lives in [`implementation/`](./implementation/):

- [Project Context](./implementation/PROJECT_CONTEXT.md)
- [Agent Guidelines](./implementation/AGENTS.md)
- [Changelog & Decision Log](./implementation/CHANGELOG.md)
- [Implementation Specification](./implementation/IMPLEMENTATION_SPEC.md)

## Architecture (Phase 1: Foundation)

- **Frontend:** React + TypeScript + Vite + Tailwind CSS + TanStack Query + Axios + Lucide React (`frontend/`)
- **Backend:** Python + FastAPI + Pydantic v2 + SQLAlchemy 2 + Alembic + Psycopg 3 (`backend/`)
- **Database:** PostgreSQL 16 (`docker-compose.yml` or local PostgreSQL instance)

## Local Setup

### 1. Environment variables

Copy `.env.example` to `.env` at the repository root:

```powershell
Copy-Item .env.example .env
```

### 2. Start PostgreSQL

With Docker Compose:

```powershell
docker compose up -d postgres
```

Or ensure a local PostgreSQL 16 instance is running and matches `DATABASE_URL` in `.env`.

### 3. Backend setup and migrations

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Verify the health endpoint at `http://localhost:8000/api/v1/health`.

### 4. Frontend setup

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open `http://localhost:5173` in your browser.

### 5. Run backend tests

```powershell
cd backend
pytest
```
