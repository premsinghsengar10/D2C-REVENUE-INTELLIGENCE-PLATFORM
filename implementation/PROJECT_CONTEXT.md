# PROJECT CONTEXT — D2C Revenue Intelligence Platform

> **Purpose:** Compact handoff context for a new AI model or coding assistant. Read this file first. Open `docs/IMPLEMENTATION_SPEC.md` only for detailed design and implementation requirements. This file intentionally keeps the essential context short to reduce repeated context loading.

## 1. What we are building

An independent personal project: an **AI-assisted D2C Revenue Intelligence Platform**. It collects real, publicly available internet data, stores source evidence, analyses it with deterministic Python analytics and existing pretrained AI models, and displays traceable insights to help understand markets, competitors, advertising creatives, websites, products, public customer feedback and creators.

Longer-term, businesses may explicitly connect their own ecommerce, advertising and analytics accounts so the product can analyse actual revenue, CAC, ROAS, contribution profit, retention and creator-attributed orders. That private data layer is a future phase, not part of the public-data MVP.

## 2. Hard rules — do not violate

- This is a **personal independent project**. Do not mention, use or add Monkey Troopers, employer, client, or any work-brand information, data, campaigns, examples or credentials.
- Use **real internet data** for production research. Never invent observations. Synthetic data is allowed only as clearly labelled test fixtures.
- The user does **not** want to train their own foundation model/LLM. Use an existing pretrained model; Ollama/local inference is the preferred zero-API-cost starting point.
- Use Python/SQL for calculations and validation. Use the LLM for classification, summarisation and explanations. Do not ask the LLM to invent sales, ROAS, spend or conversion figures.
- Every external observation must retain provenance: source/provider, source URL, collection method, fetched timestamp, observed timestamp when known, and raw payload or traceable reference.
- Clearly distinguish `observed`, `platform_reported`, `ai_inferred` and `privately_verified` information.
- Public competitor data does not reveal actual sales, ad spend, ROAS, private audiences or creator-generated orders. Never claim it does.
- Actual creator revenue requires merchant/affiliate-authorised links/codes and order/commission/return data. Attributed revenue is not necessarily incremental revenue.
- Respect source terms, robots directives, API quotas, privacy and applicable law. Do not bypass login, paywall, CAPTCHA or anti-bot controls.
- Build locally and keep the initial stack open-source/free where possible. Do not promise production hosting or all APIs will remain free.
- Start with a modular monolith, not microservices/Kubernetes/Kafka.
- Do not assume implementation code already exists. Inspect the repository before editing.

## 3. Current architecture baseline

- Frontend: React + TypeScript + Vite.
- UI: Tailwind CSS + shadcn/ui (recommended).
- Server state: TanStack Query.
- Charts: Recharts.
- Backend: Python + FastAPI.
- Validation: Pydantic.
- ORM/migrations: SQLAlchemy + Alembic.
- Database: PostgreSQL with JSONB for source-specific raw payloads.
- Collection: HTTPX and approved official APIs/public access; BeautifulSoup for permitted HTML parsing; Playwright for browser testing when needed.
- Background work: separate Python worker; PostgreSQL-backed job queue initially. Redis/RQ/Celery only if real need develops.
- AI: existing pretrained model via Ollama, behind a replaceable `AIProvider` interface.
- Analytics: Python/Pandas and SQL; Scikit-learn/statistical methods only when appropriate data exists.
- Development: Git, Docker Compose optional, local-first.

## 4. MVP scope and first vertical slice

Initial public-intelligence modules:
1. Research projects/workspaces and competitors.
2. Website audit via Google PageSpeed Insights API.
3. Public competitor ad research using Meta Ad Library and Google Ads Transparency Center; start with public interface/manual structured import where API automation is unavailable or restricted.
4. YouTube Data API for permitted public video/channel metadata.
5. Product/price observations from permitted public pages.
6. Creative classification, review/theme analysis and evidence-linked AI insights using a pretrained local model.
7. Data source/job monitoring and research dashboard.

**First vertical slice:** create a research project -> submit public website URL -> queue job -> worker calls PageSpeed Insights -> save raw and normalised result in PostgreSQL -> React displays real audit data -> add Ollama explanation after the data flow works.

Do not build predictive sales/ROAS until sufficient authorised outcome data exists.

## 5. Data-source cautions

- Meta Ad Library: public interface is useful for research; do not assume the general commercial-ad API provides complete worldwide commercial ads (especially India). Do not infer sales/ROAS.
- Google Ads Transparency Center: public advertiser/ad research, not actual clicks, conversions, spend or profit.
- TikTok Creative Center: selected/top ad examples and available platform indicators; not every live ad.
- YouTube Data API: public video/channel data subject to quota; views/likes are not sales.
- Google Trends: public interest index is relative, not absolute search volume; API access may be restricted.
- PageSpeed Insights: real page performance/audit data, not a full checkout-conversion diagnosis.
- Public websites/reviews/Reddit: only collect through permitted access; follow terms, robots, rate limits and privacy rules.
- Common Crawl: historical archives, not guaranteed fresh.
- SEC EDGAR: public financial filings for relevant filing companies, not private D2C revenue.

Verify current provider terms, API access and quota before implementing any collector.

## 6. Important design concepts

- Modular monolith with separate worker process.
- Layer backend as Router -> Schema -> Service -> Repository -> SQLAlchemy/PostgreSQL.
- Common collector interface returns provenance-rich `RawRecord` objects.
- Keep original `source_records` separate from normalised domain tables.
- Store observations over time rather than destructively overwriting historical prices/metrics.
- Background jobs have durable status, retry count, timestamps and structured errors; partial source failure should not erase successful results.
- AI prompts and model versions must be recorded. Validate outputs with Pydantic.
- Every factual insight should link to `insight_evidence` and source records.
- Treat internet content as untrusted; defend against prompt injection and SSRF.
- Keep public intelligence and future private authorised business intelligence logically and permissionally separate.

## 7. Product capabilities planned beyond the first slice

- Competitor and ad/creative intelligence.
- Website and product intelligence.
- Market/customer-voice research.
- Public creator discovery and relevance scoring.
- AI revenue case-study research engine.
- Evidence-backed marketing recommendations.
- Later: authorised Shopify/Meta/Google Ads/GA4/CRM/checkout/logistics integrations; actual order attribution, contribution profit, retention and validated forecasts; approval-based actions.

## 8. Decisions not final yet

- Final product name/branding.
- First customer segment: D2C brands, agencies or both. Both was suggested, not confirmed.
- Personal/internal pilot then SaaS was suggested, not confirmed.
- Approval-based execution was suggested for a later phase; MVP is read-only.
- Exact local AI model depends on the user's RAM/GPU and quality tests.
- Exact first market/category for research is not final.

Do not silently turn a recommendation into a confirmed user decision. Use sensible defaults for coding and note them in the changelog.

## 9. Project status at handoff

**Status: Phase 1 Foundation scaffolded and offline-verified; live PostgreSQL verification pending.**
- Implemented: root `.gitignore`, `.env.example`, `docker-compose.yml`, `README.md`; FastAPI backend (`backend/`) with `/health` and `/api/v1/health`, core SQLAlchemy models, Alembic migration `0001_initial_core_schema`, and passing unit tests (`5 passed`); React + Vite + TypeScript + Tailwind + TanStack Query + Axios frontend (`frontend/`) with passing `tsc -b && vite build`.
- Pending to close Phase 1: start PostgreSQL (Docker or local install not yet present on Windows host), run `python -m alembic upgrade head`, and verify live frontend -> FastAPI -> PostgreSQL health check end-to-end. Note: Windows Application Control blocked `psycopg_binary` `libpq.dll` and `.venv/Scripts/alembic.exe`; use `python -m alembic` and consider pure-Python `pg8000` or system `libpq` if `psycopg_binary` remains blocked.

## 10. How a new model/coding agent should work

1. Read `PROJECT_CONTEXT.md` first.
2. Read relevant sections of `docs/IMPLEMENTATION_SPEC.md` before making architectural changes.
3. Read `CHANGELOG.md` and `AGENTS.md`.
4. Inspect the repository and current git status before editing. The actual code and latest changelog always override this initial planning snapshot where they conflict.
5. Do not ask the user to repeat information already in these files.
6. Before coding, give a concise plan and identify assumptions.
7. Make small, testable changes. Run relevant tests and report actual results; never claim tests passed unless they were run.
8. Update `CHANGELOG.md` after each meaningful change: date, files, behaviour, tests, decisions and known issues.
9. If architecture or scope changes, update the relevant implementation spec and this context file. Keep this context file compact.
10. Never add employer/brand-specific context or credentials.

## 11. Reusable handoff prompt

You are continuing work on the user's independent D2C Revenue Intelligence Platform. Read `PROJECT_CONTEXT.md`, `AGENTS.md`, `CHANGELOG.md`, and the relevant section of `docs/IMPLEMENTATION_SPEC.md` before acting. Preserve the hard rules: real public data, source provenance, existing pretrained model only (no custom foundation-model training), no invented revenue/performance claims, no employer/brand information, and open-source/local-first development. Inspect the current repository and git status; do not assume code exists. Continue from the latest recorded project state, implement the smallest useful vertical slice, run tests, explain actual results, and update the changelog and context when project state changes.
