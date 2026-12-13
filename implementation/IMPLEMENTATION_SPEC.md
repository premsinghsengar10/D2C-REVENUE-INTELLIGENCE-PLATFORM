# D2C Revenue Intelligence Platform — Implementation Specification

**Document version:** 0.1  
**Created:** 13 December 2026  
**Status:** Product and architecture blueprint; implementation has not started  
**Project type:** Independent personal project; potential future SaaS  
**Primary architecture:** React + TypeScript frontend, FastAPI modular-monolith backend, PostgreSQL, Python workers, existing pretrained AI models

---

## 1. Executive summary

Build an AI-assisted D2C Revenue Intelligence Platform that gathers real, publicly available internet information, organises it into a traceable dataset, analyses it with deterministic analytics and existing pretrained AI models, and presents evidence-backed business insights.

The platform should help a user answer questions such as:

1. What are competitors advertising, and how are their messages and creative formats changing?
2. What products, prices, offers and customer pain points are visible in a market?
3. What can be learned from publicly available ad examples, videos, reviews, websites and documented business case studies?
4. Which website issues can be detected through public-page testing and PageSpeed data?
5. Which creators or marketing partners appear relevant based on public signals?
6. What recommendations are supported by the collected evidence?
7. When a business later connects its own accounts, which campaigns, customer cohorts, products, creators and channels produce verified revenue and contribution profit?

The product is not simply an ad generator or a chatbot. Its differentiator is the combination of multi-source research, source provenance, business analytics, AI-assisted interpretation and (in a later phase) authorised first-party revenue data.

### Core product principle

**Real data first. Evidence before conclusions. AI explains and assists; it must not invent missing metrics.**

---

## 2. Context and non-negotiable project boundaries

This is an independent personal project. It must remain separate from the user's employment, clients, employers and any brands they work with.

### Explicit exclusions

- Do not include Monkey Troopers, its operations, campaigns, data, products, people, accounts or examples.
- Do not use employer or client confidential information.
- Do not assume access to anyone's private Shopify, Meta, Google Ads, CRM, customer or order data.
- Do not present competitor sales, ROAS, CAC, customer lists, conversion rates or creator-attributed revenue as publicly knowable unless a reliable source explicitly publishes those figures.
- Do not train a foundation model or build a custom LLM as part of the initial product.
- Do not fabricate sample observations and label them as real. Demo fixtures must be visibly labelled as synthetic; production research must use collected evidence.

### Agreed direction from planning

- Use real information available from the internet wherever access is lawful and permitted.
- Use existing pretrained AI models; the first implementation should support local inference through Ollama.
- Start with public intelligence. Add private business intelligence only through explicit, authorised integrations later.
- Keep the initial project inexpensive: develop locally, prefer open-source software and free API tiers, and avoid paid AI API requirements.
- Use FastAPI and React.
- Prefer a modular monolith over microservices for the first release.
- Use background jobs for collection and AI analysis so API requests remain responsive.
- Preserve source URL, collection time, observation time, raw payload and method for every external observation.
- Make recommendations evidence-backed and show their limitations.

### Decisions that are recommended but not yet confirmed by the user

1. **Target customer:** A product usable by both D2C brands and agencies is the recommended direction, but the initial target segment still needs confirmation.
2. **Go-to-market:** Internal/personal pilot first, followed by a possible SaaS product, is recommended but not final.
3. **Automation:** Approval-based actions are recommended for future integrations. The MVP should be read-only and research-focused.
4. **Branding/product name:** “D2C Revenue Intelligence Platform” is a working description, not a final commercial name.

---

## 3. Product goals and success criteria

### 3.1 MVP goal

A user can create a research project, enter an industry/country/category and competitor websites, collect genuine public information from supported sources, view normalised observations, run an existing local AI model to classify/summarise selected evidence, and inspect every insight's supporting sources.

### 3.2 MVP success criteria

The first usable vertical slice should allow a user to:

1. Start the app locally.
2. Create a research project.
3. Submit a public website URL for an audit.
4. Create a background job and receive a job ID immediately.
5. Collect a real PageSpeed Insights result (using a valid API key where required).
6. Store the original response and normalised audit observations in PostgreSQL.
7. Run an existing pretrained local model to explain selected findings.
8. Save a structured insight linked to the source record.
9. View the result in React with source and timestamp details.

### 3.3 Non-goals for MVP

- Predicting another company's actual sales or ROAS from public advertisements.
- Claiming that an ad is profitable merely because it has been visible for a long time.
- Automatically changing bids, budgets, audiences or campaigns.
- Accessing private accounts without explicit authorisation.
- Building a complete global crawler or scraping sites behind logins/paywalls.
- Training or fine-tuning a proprietary foundation model.
- Launching a production multi-tenant SaaS before security, privacy, billing and reliability are designed.
- Guaranteeing that every third-party source has a free and stable API.

---

## 4. Product modules and functional scope

### Module 1 — Research workspace and projects

Users organise research into workspaces and projects.

Project attributes:
- Name
- Industry
- Country/market
- Product category
- Search terms
- Competitor list
- Enabled data sources
- Created/updated timestamps
- Collection preferences

### Module 2 — Competitor intelligence

Collect and compare public information about selected competitors:
- Public company/brand identity and website
- Public product listings
- Public prices, offers and availability observations
- Website structure and landing-page URLs
- Publicly visible advertisements where accessible
- Public social/video content where access is permitted
- Publicly documented partnerships and case studies

Every item must retain a source URL and collection timestamp. Competitor data is an observation at a point in time, not a complete view of the business.

### Module 3 — Advertising intelligence

Research publicly visible ads and creative examples from:
- Meta Ad Library
- Google Ads Transparency Center
- TikTok Creative Center
- Publicly accessible video/content sources where permitted

Normalise available fields such as advertiser, platform, ad text, headline, format, landing-page URL, country, first/last observed dates and source links.

Do not assume public ad libraries expose actual spend, clicks, sales, ROAS, audience composition or purchase conversion. If a platform provides a visible indicator, store the exact metric definition and source; never transform a visibility or impression-range indicator into a sales metric.

### Module 4 — Creative intelligence

Use an existing pretrained vision-language/LLM model to classify visible creative attributes:
- Format: static image, video, carousel, creator/UGC-style, product demo, lifestyle, testimonial, etc.
- Hook/opening style
- Product visibility
- Messaging angle: price, quality, convenience, feature, social proof, gifting, etc.
- Offer type: discount, bundle, free delivery, gift, none/unknown
- Call to action
- On-screen text/transcript, where available and lawfully obtained

The AI can describe and classify a creative. It cannot call it a “winning ad” or “profitable ad” without outcome evidence from an authorised advertiser or a trustworthy published case study.

### Module 5 — Website intelligence

Use Google PageSpeed Insights API and a permitted public-page crawler to examine:
- Performance and Core Web Vitals where available
- Accessibility signals
- Best-practice and SEO audit signals
- Broken links and missing page elements where testable
- Product page information and public offer presentation
- Mobile/desktop page behaviour where browser testing is appropriate

Do not claim that a page audit identifies every conversion problem. Checkout, payment, shipping and order completion often require authorised test access or merchant-side event data.

### Module 6 — Market and customer-voice intelligence

Analyse accessible public information such as:
- Search-interest trends
- Public product reviews
- Public community discussions
- Public product Q&A
- Public video comments where source terms permit access

Use cases:
- Cluster recurring customer pain points
- Identify product feature requests
- Summarise positive/negative themes
- Compare positioning and offers
- Discover emerging topics

Public discussion volume is not equivalent to market size. Google Trends is a relative-interest index, not absolute search volume.

### Module 7 — People and creator intelligence

Discover relevant public creators, UGC producers, affiliates, agencies and marketing practitioners using permitted public sources.

Public signals may include:
- Content category and subject relevance
- Public follower/subscriber counts
- Public engagement indicators and their capture dates
- Posting frequency, where observable
- Publicly declared brand collaborations
- Public contact/business links, if intentionally published
- Content format and product relevance

Do not infer private audience demographics, actual sales, customer lists or reliable conversion rates from public profile metrics.

**Actual creator revenue measurement is a later, merchant-authorised feature.** It requires unique tracked links/codes and order/commission/return data from the merchant or affiliate platform. Distinguish:
- Attributed revenue: credited under a stated attribution rule.
- Incremental revenue: additional revenue caused by the activity, preferably measured with a holdout or controlled test.
- Contribution profit: net sales less product cost and relevant variable costs, creator fee and commission.

### Module 8 — AI revenue research engine

Search and organise documented examples of businesses using AI to improve revenue, conversion, retention, operations or profitability.

Store:
- Company and industry
- AI use case
- Business problem
- Implementation description
- Published outcome/metric
- Publication date and event period (if different)
- Technology/provider involved
- Source URL
- Whether the result is company-reported, vendor-reported or independently validated
- Methodology and limitations, where available

Never present vendor-reported case-study metrics as independently audited facts.

### Module 9 — Analytics and insights

Calculate metrics from actual available fields, such as:
- Ad count and format distribution
- Observed creative changes over time
- Public product price changes
- Website audit score changes
- Public review theme frequency
- Creator public activity/engagement observations
- Data freshness and source coverage

Generate recommendations only when the evidence supports them. Include an evidence list, uncertainty, date range and known limitations.

### Module 10 — Future private business intelligence

Optional future integrations, only after a business explicitly connects and authorises them:
- Shopify or another ecommerce platform
- Meta Marketing API
- Google Ads API
- GA4
- CRM/WhatsApp platform
- Checkout/payment provider
- Inventory, fulfilment, returns and logistics systems

This layer can support real campaign purchases, CAC, AOV, contribution margin, LTV, cancellations, returns, RTO, creator order attribution and budget forecasts. It must be logically and permissionally separate from public competitor intelligence.

---

## 5. Real data sources and access strategy

The project must favour official APIs and documented public interfaces. Availability, API permissions, costs, quotas and terms can change. Verify current provider documentation before implementing a collector.

| Source | Intended use | Initial collection approach | Important limitation |
|---|---|---|---|
| Meta Ad Library | Public ad creative and advertiser research | Public interface/manual structured import first; use API only for eligible data and permissions | General commercial-ad API coverage is not globally complete; do not assume India commercial ads are available via API. Public ads do not reveal actual sales/ROAS. |
| Google Ads Transparency Center | Public advertiser/ad creative research | Public interface and permitted collection/import | Does not reveal actual clicks, conversions, spend or ROAS. |
| TikTok Creative Center | Creative examples and available performance indicators | Public research; API/access only if officially available | Top Ads is a selected/authorised collection, not every live ad. Available metrics have platform-specific definitions. |
| YouTube Data API v3 | Public videos, channels and permitted engagement metadata | Official API with API key and quota controls | Public engagement is not a proxy for ecommerce sales. Quotas apply. |
| Google Trends | Relative search interest | Public interface/manual import initially; API only if access is granted | API access may be restricted/alpha; index is relative, not absolute search volume. |
| PageSpeed Insights API | Public URL performance and Lighthouse audit data | Official API | Tests a page under defined conditions; not a full conversion/checkout audit. API key/quotas may apply. |
| Public ecommerce websites | Public product title, price, offer, description, availability and page structure | Respectful crawler or manual import | Follow terms, robots directives, rate limits and applicable law; do not bypass login, paywall or anti-bot controls. |
| Reddit | Public discussions/reviews where access is permitted | Official API or approved export/access method | Terms and API availability may change; do not assume unlimited free collection. |
| Common Crawl | Historical public web archive research | Official index/data access | Useful for historical snapshots; not necessarily fresh or complete. |
| SEC EDGAR | Public financial filings of reporting entities | Official public data APIs/files | Covers relevant filing entities, not ordinary private D2C brands. |
| Public annual reports/case studies | Documented company outcomes and AI use cases | Official company/provider publication, saved with publication date | Vendor/company-reported results may not be independently audited. |

### Data-source adapter contract

Every source adapter must define:
- Source name and source type
- Access mode: official API, permitted public page, manual import, licensed export
- Required credentials (if any)
- Rate limit/quota behaviour
- Terms/robots/access notes
- Supported record types
- Collection timestamp
- Source URL for each record
- Error classification and retry policy

Do not build the product around brittle scraping of interfaces that prohibit automation. If a source cannot be collected automatically within its rules, support a manual research/import workflow.

---

## 6. High-Level Design (HLD)

### 6.1 Architecture choice

Use a **modular monolith** with separate Python worker process(es). All business modules initially live in one FastAPI codebase and share one PostgreSQL database. The worker is a separately run process using the same application packages.

Benefits:
- Simple local development and zero/low-cost deployment
- Fewer infrastructure dependencies
- Clear module boundaries
- Easy debugging
- Can split components later if real scaling requirements arise

Do not start with Kubernetes, Kafka, microservices or a distributed database.

### 6.2 Component diagram

```mermaid
flowchart TB
    U[User] --> FE[React + TypeScript]
    FE --> API[FastAPI REST API]
    API --> AUTH[Auth and Workspace]
    API --> PROJECT[Research Project Service]
    API --> JOBS[Job Management]
    API --> READ[Dashboard and Query APIs]
    AUTH --> DB[(PostgreSQL)]
    PROJECT --> DB
    JOBS --> DB
    READ --> DB
    DB --> WORKER[Python Background Worker]
    WORKER --> ADAPTERS[Source Adapter Layer]
    ADAPTERS --> META[Meta Ad Library]
    ADAPTERS --> GOOGLE[Google Ads Transparency]
    ADAPTERS --> YOUTUBE[YouTube API]
    ADAPTERS --> TRENDS[Google Trends]
    ADAPTERS --> WEB[Public Websites]
    ADAPTERS --> PSI[PageSpeed Insights]
    ADAPTERS --> REDDIT[Reddit / other permitted sources]
    ADAPTERS --> RAW[Raw Source Records]
    RAW --> NORMALIZE[Validation and Normalisation]
    NORMALIZE --> DB
    DB --> ANALYTICS[Python Analytics]
    DB --> AI[AI Analysis Service]
    AI --> OLLAMA[Existing Pretrained Model via Ollama]
    ANALYTICS --> INSIGHTS[Insight and Recommendation Service]
    OLLAMA --> INSIGHTS
    INSIGHTS --> DB
    READ --> FE
```

### 6.3 Component responsibilities

| Component | Responsibility |
|---|---|
| React frontend | Search, project management, dashboards, source viewing and report UI |
| FastAPI | REST endpoints, validation, access checks and orchestration |
| Auth/workspace | User identity and workspace isolation |
| Research service | Create and manage projects and competitor lists |
| Job service | Queue collection/analysis tasks and expose status |
| Python worker | Process long-running collection and analysis work |
| Source adapters | Talk to official APIs or permitted public sources |
| Ingestion service | Validate, fingerprint, normalise and persist observations |
| PostgreSQL | Primary persistent store for metadata, observations and results |
| Analytics service | Deterministic calculations and statistical comparisons |
| AI provider/service | Invoke replaceable pretrained models and validate output |
| Insight service | Combine evidence and analysis into explainable findings |
| Object storage | Optional later storage for large screenshots/images/videos; do not put large binary assets directly in PostgreSQL |

### 6.4 Data flow

```mermaid
flowchart LR
    A[Public Internet Source] --> B[Collector]
    B --> C[Raw Record]
    C --> D[Validate and Deduplicate]
    D --> E[Normalise]
    E --> F[(PostgreSQL)]
    F --> G[Analytics]
    F --> H[AI Analysis]
    G --> I[Insight Builder]
    H --> I
    I --> J[Insight + Evidence Links]
    J --> K[React Dashboard]
```

### 6.5 Public vs private data boundary

Keep two logical domains:

**Public Intelligence**
- Public observations
- Competitor data
- Public creative and product information
- Public websites, search interest and creator content
- Published case studies and financial reports

**Private Business Intelligence (future)**
- Authorised account data
- Customer/order information
- Campaign spend and conversion data
- Actual creator/affiliate order attribution
- Product cost and contribution margin

The two domains may be compared only when permissions and data contracts allow it. Never infer private competitor facts from public signals.

---

## 7. Low-Level Design (LLD)

### 7.1 Backend layering

Use this request flow:

`API Router -> Service -> Repository -> SQLAlchemy model/PostgreSQL`

- **Router:** HTTP path, request parsing, response status, dependency injection and auth checks.
- **Schema:** Pydantic request/response validation.
- **Service:** Business rules and orchestration.
- **Repository:** Database queries and persistence.
- **Model:** SQLAlchemy database mapping.
- **Collector:** External source integration.
- **Worker:** Background execution.
- **AI provider:** Replaceable interface to an existing model.

Routers should not contain raw SQL, lengthy analytics or direct LLM prompt logic.

### 7.2 Recommended backend structure

```text
backend/
  app/
    main.py
    core/
      config.py
      security.py
      logging.py
      exceptions.py
    api/
      v1/
        router.py
        research_projects.py
        competitors.py
        advertisements.py
        websites.py
        creators.py
        products.py
        insights.py
        jobs.py
        sources.py
        imports.py
    models/
    schemas/
    repositories/
    services/
      research_service.py
      ingestion_service.py
      analytics_service.py
      website_service.py
      insight_service.py
      job_service.py
    collectors/
      base.py
      pagespeed.py
      youtube.py
      trends_manual.py
      public_website.py
      ad_library_import.py
      google_transparency_import.py
    ai/
      base.py
      ollama_provider.py
      prompts.py
      analysis_service.py
      output_schemas.py
    workers/
      worker.py
      handlers.py
    database/
      base.py
      session.py
  migrations/
  tests/
  requirements.txt
  .env.example
```

### 7.3 Recommended frontend structure

```text
frontend/
  src/
    app/
      App.tsx
      routes.tsx
    components/
      layout/
      common/
      charts/
      tables/
      evidence/
    features/
      dashboard/
      research/
      competitors/
      ads/
      creatives/
      websites/
      creators/
      products/
      insights/
      data-sources/
      jobs/
    services/
      api.ts
      endpoints.ts
    hooks/
    types/
    utils/
```

Use TanStack Query for server-state fetching, caching, retries and invalidation. Use React state for local component state. Do not add Redux until a concrete need exists.

### 7.4 Database design

Use UUID primary keys, UTC timestamps, foreign keys, database constraints and indexes. Use PostgreSQL `JSONB` for source-specific raw payloads while keeping frequently queried fields in typed columns.

#### Core tables

| Table | Important fields / purpose |
|---|---|
| `users` | id, email, password_hash or external auth ID, created_at |
| `workspaces` | id, name, owner_id, created_at |
| `workspace_members` | workspace_id, user_id, role |
| `research_projects` | id, workspace_id, name, industry, country, category, settings_json, created_at |
| `competitors` | id, workspace_id, name, domain, country, public_profile_url |
| `project_competitors` | project_id, competitor_id, added_at |
| `data_sources` | id, provider_key, display_name, access_mode, enabled, documentation_url |
| `collection_jobs` | id, project_id, source_id, job_type, status, attempts, input_json, result_json, error, scheduled_at, started_at, finished_at |
| `source_records` | id, workspace_id, project_id, source_id, job_id, external_id, record_type, source_url, raw_payload JSONB, payload_hash, collection_method, observed_at, fetched_at |
| `advertisements` | id, competitor_id, source_record_id, platform, platform_ad_id, ad_text, headline, landing_url, country, format, first_seen_at, last_seen_at |
| `creative_assets` | id, advertisement_id, asset_type, source_url, local_object_key (optional), metadata_json |
| `creative_analyses` | id, advertisement_id, model_provider, model_name, prompt_version, structured_output JSONB, confidence_label, created_at |
| `websites` | id, competitor_id, url, domain, page_type |
| `website_audits` | id, website_id, source_record_id, device_type, performance_score, accessibility_score, seo_score, best_practices_score, audit_json JSONB, audited_at |
| `product_listings` | id, competitor_id, source_record_id, product_name, product_url, current_price, currency, compare_at_price, availability, attributes_json |
| `creators` | id, platform, handle, profile_url, display_name, category, country, last_observed_at |
| `creator_posts` | id, creator_id, source_record_id, post_url, caption, published_at, public_metrics_json |
| `metric_observations` | id, entity_type, entity_id, metric_name, metric_value, unit, measurement_method, source_record_id, observed_at |
| `insights` | id, project_id, title, finding, recommendation, evidence_type, confidence_label, limitations, analysis_run_id, created_at |
| `insight_evidence` | id, insight_id, source_record_id, evidence_description, relevance |
| `ai_runs` | id, provider, model_name, prompt_version, input_record_ids, output_json, status, error, created_at |

#### Database rules

1. Preserve source raw payloads. Do not overwrite original observations when normalising.
2. Store observations over time; a new price or metric observation should normally be a new row, not a destructive update.
3. Use a fingerprint/hash for duplicate detection.
4. Add indexes for `workspace_id`, `project_id`, `source_id`, `record_type`, `observed_at`, `fetched_at`, and commonly filtered competitor/platform fields.
5. Enforce workspace ownership in every query and foreign-key relationship where practical.
6. Store money as numeric decimal plus ISO currency code; do not mix currencies without explicit conversion metadata.
7. Store dates in UTC and retain the original timezone where it matters.
8. Preserve metric definition and collection method. A number without a definition is not useful evidence.
9. Make external identifiers nullable because not every public source supplies a stable ID.
10. Keep images/videos as external references or object-storage objects; do not store large binary blobs in normal database rows.

### 7.5 Data collector interface

All collectors should implement the same contract and return raw, provenance-rich records.

Conceptual Python interface:

```python
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any
from pydantic import BaseModel, HttpUrl

class RawRecord(BaseModel):
    source_key: str
    record_type: str
    source_url: HttpUrl
    external_id: str | None = None
    observed_at: datetime | None = None
    fetched_at: datetime
    collection_method: str
    payload: dict[str, Any]

class BaseCollector(ABC):
    @abstractmethod
    async def collect(self, query: dict[str, Any]) -> list[RawRecord]:
        raise NotImplementedError
```

Collector rules:
- Use `httpx.AsyncClient` for supported HTTP APIs.
- Use Playwright only where browser rendering/testing is genuinely required and permitted.
- Use timeouts, bounded retries and exponential backoff for transient errors.
- Respect provider quotas and `Retry-After` headers.
- Never bypass authentication, paywalls, CAPTCHA or anti-bot controls.
- Validate URL schemes and destinations before making requests.
- Persist raw results before running transformations where feasible.
- Return explicit errors for unavailable/unsupported sources; do not silently fabricate data.

### 7.6 Ingestion and normalisation

Pipeline:

1. Receive `RawRecord` from collector/import.
2. Validate required provenance fields.
3. Compute stable content fingerprint.
4. Check duplicates according to source + external ID/fingerprint.
5. Save original payload in `source_records`.
6. Map known fields into normalised domain tables.
7. Record field-level unknowns instead of guessing.
8. Preserve observed/fetched timestamps.
9. Trigger analysis only after persistence succeeds.

### 7.7 Background jobs

For the first local version, use a PostgreSQL-backed job queue and a separate Python worker process. A worker can claim jobs using safe transactional locking (for example, `FOR UPDATE SKIP LOCKED`). This avoids requiring Redis on day one.

Possible later upgrade: Redis + RQ/Celery if throughput or distributed scheduling requires it.

Job states:

`PENDING -> RUNNING -> SUCCEEDED | PARTIAL | FAILED`

A retry may return a transient failed job to `PENDING`/`RETRY_WAIT`, subject to a maximum attempt count.

Each job should store:
- job ID
- project/workspace ID
- source/provider
- job type
- input parameters
- status
- attempt count
- created/started/finished timestamps
- result counts
- structured error category/message
- retry-after or next-run time

A source failure should not erase successful results from other sources. Support partial completion.

### 7.8 AI service design

Use an abstraction so the provider can be swapped without rewriting business services.

```python
class AIProvider:
    async def generate_structured(
        self,
        *,
        task: str,
        evidence: list[dict],
        output_schema: dict,
    ) -> dict:
        raise NotImplementedError
```

Initial provider: Ollama using an installed pretrained model. Model choice depends on local RAM/VRAM and quality testing; a small Qwen/Gemma-class model can be evaluated locally but is not a hard architectural dependency.

AI tasks:
- Creative classification
- Ad copy/message classification
- Public review/comment theme extraction
- Competitor product-page summarisation
- Public case-study extraction
- Explanation of deterministic analytics
- Recommendation drafting based on supplied evidence

Do not use the LLM for arithmetic, source-of-truth metrics or unsupported sales forecasts. Calculate metrics in Python/SQL, then pass relevant results and evidence to the LLM.

Every AI run must record provider, model, prompt version, input record IDs, output, validation status and timestamp.

Validate structured output with Pydantic. If validation fails, retry carefully or mark the analysis failed; do not save malformed output as trusted insight.

### 7.9 Insight generation contract

Each insight should include:
- Title
- Finding
- Recommendation
- Evidence type: `observed`, `platform_reported`, `ai_inferred`, or `privately_verified`
- Supporting source-record IDs
- Source URLs
- Observation/fetch dates
- Confidence label and explanation
- Limitations/unknowns
- Model and prompt version if AI-generated

Do not label an uncalibrated LLM confidence number as a statistical probability. Use qualitative labels such as `low`, `medium`, `high` only with explicit internal criteria, or omit confidence until calibrated.

### 7.10 API design

Use versioned REST APIs under `/api/v1`.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/research-projects` | Create project |
| GET | `/research-projects` | List projects |
| GET | `/research-projects/{project_id}` | Get project |
| PATCH | `/research-projects/{project_id}` | Update project |
| POST | `/research-projects/{project_id}/competitors` | Add competitor |
| GET | `/research-projects/{project_id}/competitors` | List competitors |
| POST | `/research-projects/{project_id}/collect` | Queue collection |
| GET | `/jobs/{job_id}` | Check job status |
| GET | `/research-projects/{project_id}/advertisements` | List public ads |
| GET | `/research-projects/{project_id}/products` | List product observations |
| POST | `/websites/audits` | Queue website audit |
| GET | `/websites/{website_id}/audits` | List audit history |
| GET | `/research-projects/{project_id}/creators` | List discovered creators |
| POST | `/research-projects/{project_id}/insights/generate` | Queue AI analysis |
| GET | `/research-projects/{project_id}/insights` | List insights |
| GET | `/insights/{insight_id}` | Insight detail and evidence |
| GET | `/data-sources` | List supported sources/status |
| POST | `/imports` | Import permitted CSV/JSON data |

Use pagination for list endpoints. Validate filters and sort fields. Return consistent error schemas. Do not expose internal filesystem paths, stack traces or secrets.

Example collection request:

```json
{
  "source_keys": ["google_pagespeed", "youtube_api"],
  "query": {
    "country": "IN",
    "category": "backpacks",
    "competitor_domains": ["example.com"]
  }
}
```

Example response:

```json
{
  "job_id": "server-generated-uuid",
  "status": "PENDING",
  "message": "Collection job queued"
}
```

The job response contains actual status and counts at runtime. Any documentation examples are schemas, not collected facts.

### 7.11 Frontend screens

Initial screens:
1. Login/workspace selection (can be simplified to a single local user during the first local prototype).
2. Dashboard: research project overview, collection health, recent insights and data freshness.
3. Create research project: industry, country, category, keywords and competitor domains.
4. Competitor list/detail.
5. Advertising research: ad records, platform, copy, creative reference, dates and source links.
6. Creative analysis: model labels and evidence, clearly distinguished from performance results.
7. Website intelligence: PageSpeed scores, Lighthouse issues and audit history.
8. Product research: public price/product observations over time.
9. Creator research: public profile/content observations and evidence; no invented sales.
10. Insights: recommendations, evidence links, limitations and dates.
11. Data sources/jobs: supported/unsupported sources, quotas/status, job history and errors.

Recommended frontend stack:
- React + TypeScript + Vite
- Tailwind CSS + shadcn/ui
- React Router
- TanStack Query
- Recharts
- Lucide icons
- Zod (optional frontend validation)

### 7.12 Authentication and workspace isolation

For local MVP, a simple development login may be used, but do not ship production credentials or insecure shortcuts.

For SaaS readiness:
- Use secure password hashing or a trusted auth provider.
- Use HTTP-only, Secure, SameSite cookies or a carefully managed token strategy.
- Enforce workspace membership on every object access.
- Add role-based access such as owner/admin/member/viewer.
- Keep provider API keys in backend environment/secret storage only.
- Never expose source API keys in React bundles.

---

## 8. Revenue intelligence: what can and cannot be known

This distinction is central to product trustworthiness.

### 8.1 Public internet can support

- Which public ads/creatives are visible
- What messages, offers and landing pages are used
- Public product prices and availability observed at collection time
- Public website performance diagnostics
- Public creator content, profile information and visible engagement indicators
- Public reviews and discussions
- Publicly reported company/AI case-study outcomes
- Public financial filings for reporting companies

### 8.2 Public internet usually cannot establish

- A competitor's actual sales or revenue
- Actual ad spend, ROAS, CPA or profit
- Private audience demographics or buyer lists
- Creator-attributed orders and commission
- True repeat purchase rate or LTV for private stores
- Whether an observed ad is profitable
- Whether a public engagement signal caused a purchase

### 8.3 Future verified revenue calculations

Only with authorised merchant/affiliate data:

- Net sales = gross item sales - discounts - refunds/returns (define taxes/shipping policy explicitly).
- ROAS = attributed conversion value / ad spend, using a named platform attribution definition.
- CAC = acquisition spend / new customers, with spend scope clearly defined.
- Contribution profit = net sales - COGS - shipping/fulfilment - payment fees - discounts/returns costs - commissions/creator fees - other variable costs.
- Break-even ROAS = 1 / contribution margin percentage, when contribution margin is defined consistently and positive.
- Incremental revenue should be estimated with holdout/controlled experiments where practical; attributed revenue alone is not proof of causality.

Store each platform's reported attribution separately. Do not add Meta, Google and GA4 attributed revenue together. Build a separate reconciled merchant-level order view.

---

## 9. Security, privacy, legal and data quality requirements

1. Respect website terms of service, robots directives, API policies, rate limits and applicable law.
2. Use official APIs where available. Use manual import when automated collection is not permitted or not reliably available.
3. Do not bypass login, paywall, CAPTCHA, access control or anti-bot restrictions.
4. Do not harvest private personal information. Keep public creator research to information intentionally made public and needed for the stated use case.
5. Validate user-submitted URLs and block localhost, private, link-local and cloud metadata IP ranges to mitigate SSRF. Revalidate redirects and DNS resolutions.
6. Treat collected webpage/ad text as untrusted. It may contain prompt-injection attempts. Never allow source content to invoke tools or override system instructions.
7. Keep credentials in `.env` locally and secret storage in production. Commit only `.env.example`.
8. Redact secrets and personal data from application logs.
9. Apply workspace authorization checks to every read/write endpoint.
10. Keep source, timestamp, collection method, data definition and known limitations attached to observations.
11. Distinguish missing values from zero. Do not fill missing performance metrics with fabricated values.
12. Implement retention/deletion controls before handling user-authorised private customer data.
13. For large images/media, store references and permitted cached assets in object storage with retention controls.

---

## 10. Testing strategy

### Unit tests
- Source adapter parsing
- Schema validation
- URL validation and SSRF protection
- Normalisation and deduplication
- Metric calculations
- AI output validation
- Workspace permission checks

### Integration tests
- FastAPI + PostgreSQL CRUD
- Background job creation/claim/retry
- PageSpeed collector using mocked HTTP responses
- Ollama provider using a mocked local endpoint
- Import pipeline

### End-to-end tests
- Create a research project
- Submit website audit
- Observe job status
- View audit result
- Generate evidence-linked insight

Use Playwright for frontend E2E tests and browser checks. Do not make tests depend on unstable third-party live pages; use recorded fixtures for tests and live sources for real research runs.

### Data quality checks
- Source URL is present and valid.
- Collection timestamp is present.
- Observed timestamp is nullable when unknown, not invented.
- Payload fingerprint is stable.
- Duplicate records are handled correctly.
- Currency and metric units are explicit.
- AI insight links to at least one evidence record when claiming a factual finding.

---

## 11. Cost-conscious development and deployment

### Local-first setup

Develop locally before using cloud hosting. The local version can run:
- React/Vite dev server
- FastAPI with Uvicorn
- PostgreSQL via local install or Docker Compose
- Python worker process
- Ollama and a downloaded pretrained model

### Free/open-source-first choices

| Need | Initial choice |
|---|---|
| Code hosting | GitHub free tier |
| Frontend | React/Vite |
| Backend | FastAPI/Uvicorn |
| Database | PostgreSQL |
| ORM/migrations | SQLAlchemy/Alembic |
| AI inference | Ollama + compatible pretrained model |
| Browser testing | Playwright |
| Analytics | Python/Pandas |
| Containers | Docker Compose |

Free hosting tiers, API quotas and commercial-use rules change. Do not promise the service will remain free in production. Check the current plan, terms and limits before deployment. A free tier may sleep, pause, limit storage or disallow commercial SaaS use.

### Initial dependencies

Backend baseline (pin tested versions before committing):
- fastapi
- uvicorn[standard]
- pydantic
- pydantic-settings
- sqlalchemy
- alembic
- psycopg[binary]
- httpx
- python-dotenv
- pandas
- beautifulsoup4 (only for permitted HTML parsing)
- playwright (only for required browser testing)
- pytest
- pytest-asyncio

Do not install Redis, Celery, Kafka or a vector database until a concrete need exists.

---

## 12. Delivery roadmap

### Phase 0 — Repository and environment
- Create repository and `backend/`, `frontend/`, `docs/` structure.
- Configure Python virtual environment and Node.
- Add `.env.example`, `.gitignore`, README and initial tests.
- Start PostgreSQL locally or with Docker Compose.

**Done when:** React and FastAPI run locally; FastAPI health check succeeds; frontend can call it.

### Phase 1 — Data foundation
- SQLAlchemy models and Alembic migrations.
- Users/workspaces (can be simplified in local-only prototype).
- Research project and competitor tables.
- Data source, job and source record tables.
- Provenance and deduplication.

**Done when:** Create a project and persist a real source record through an API.

### Phase 2 — First live source: PageSpeed
- PageSpeed API key and environment configuration.
- URL safety validation.
- PageSpeed collector.
- Job creation and worker processing.
- Store raw response and normalised scores/audits.
- Website audit React page.

**Done when:** A real public URL can be audited and the result remains available after restarting the app.

### Phase 3 — Research collection
- YouTube Data API connector with quota tracking.
- Manual import templates for Meta Ad Library and Google Ads Transparency observations.
- Public website product-page collector, subject to permitted access.
- Source/record browsing and project filters.

**Done when:** Multiple source types are stored using the common source record contract.

### Phase 4 — AI analysis
- Install Ollama and benchmark suitable existing pretrained models on the user's hardware.
- Implement AI provider interface.
- Create versioned prompts and Pydantic output schemas.
- Classify creatives and summarise public reviews/pages.
- Persist AI runs and evidence links.

**Done when:** AI results are reproducible, schema-validated and traceable to input source records.

### Phase 5 — Dashboard and reporting
- Dashboard metrics based on database queries.
- Competitor comparison.
- Creative and review theme views.
- Website audit history.
- Insight detail with source links and limitations.
- CSV export.

**Done when:** A user can complete a research workflow without using database tools directly.

### Phase 6 — More sources and predictive work
- Add more permitted source adapters.
- Trend and price observations over time.
- Creator public intelligence.
- Public AI-revenue case-study library.
- Add predictive/statistical methods only when adequate, representative historical outcome data exists.

### Phase 7 — Private business intelligence (later)
- OAuth/authorised integrations for ecommerce/ad/analytics platforms.
- Consent, scopes, token storage and revocation.
- First-party orders, ad metrics, customer cohorts and costs.
- Attribution reconciliation and contribution profit.
- Creator/affiliate actual order attribution.
- Approval-based action execution only after safety controls exist.

---

## 13. Architecture decisions (initial ADR summary)

| ID | Decision | Reason | Status |
|---|---|---|---|
| ADR-001 | Modular monolith + separate worker | Simple and maintainable for solo development | Recommended |
| ADR-002 | React + TypeScript + Vite | Fast frontend development | Selected |
| ADR-003 | FastAPI + Python | One language ecosystem for APIs, collection and analytics | Selected |
| ADR-004 | PostgreSQL + JSONB | Relational data plus raw source payload flexibility | Selected |
| ADR-005 | Public intelligence first | Real data can be gathered without private account access | Selected |
| ADR-006 | Existing pretrained model via Ollama | No custom foundation-model training or required paid AI API | Selected for local MVP |
| ADR-007 | Evidence/provenance for every insight | Prevent unsupported AI claims | Mandatory |
| ADR-008 | Local-first/free-tool development | Keep initial build cost at zero where possible | Selected |
| ADR-009 | PostgreSQL-backed worker queue first | Avoid Redis until needed | Recommended |
| ADR-010 | Separate public and authorised private data | Prevent false conclusions and permission leakage | Mandatory |
| ADR-011 | No auto-execution in MVP | Keep early product read-only and safe | Selected |
| ADR-012 | Personal project only; no employer/brand context | Preserve project independence | Mandatory |

---

## 14. Open questions to resolve during implementation

These are not blockers for the first technical vertical slice:

1. Final product name and visual identity.
2. Whether the first user segment is D2C brands, agencies or both.
3. Whether the product remains a personal research tool initially or is prepared for SaaS immediately.
4. Exact authentication approach for first release.
5. Hardware available for Ollama (RAM, GPU and VRAM) and the best local model.
6. Which market/category should be used for a first public-data research test.
7. Which source providers permit automation for the chosen category and country.
8. Whether object storage is needed in V1 or external asset references are sufficient.

Do not block the foundation work on these questions. Use conservative defaults and document changes.

---

## 15. Definition of done for the first usable release

The MVP is ready for a first real-world test when:

- [ ] React and FastAPI run locally.
- [ ] PostgreSQL migrations create the required core schema.
- [ ] A research project can be created and reopened.
- [ ] A background collection job can be queued and its status queried.
- [ ] PageSpeed Insights returns genuine data for a valid public URL.
- [ ] The raw response and normalised audit are persisted.
- [ ] Every observation has source and collection provenance.
- [ ] Ollama can analyse a selected set of findings using a pretrained model.
- [ ] AI output passes schema validation.
- [ ] An insight links to source evidence and identifies limitations.
- [ ] React displays actual stored results (not hardcoded demo values).
- [ ] Basic tests cover validation, persistence, job processing and insight evidence.
- [ ] `.env` and credentials are excluded from Git.

---

## 16. Official documentation starting points

Check current documentation, policies, API access and quotas before implementing each integration:

- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- Vite: https://vite.dev/
- PostgreSQL: https://www.postgresql.org/docs/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Alembic: https://alembic.sqlalchemy.org/
- Ollama: https://ollama.com/ and https://github.com/ollama/ollama
- PageSpeed Insights API: https://developers.google.com/speed/docs/insights/v5/get-started
- YouTube Data API: https://developers.google.com/youtube/v3
- Meta Ad Library: https://www.facebook.com/ads/library/ and https://www.facebook.com/ads/library/api/
- Google Ads Transparency Center: https://adstransparency.google.com/
- TikTok Creative Center: https://ads.tiktok.com/business/creativecenter/
- Google Trends: https://trends.google.com/trends/
- Common Crawl: https://commoncrawl.org/ and https://index.commoncrawl.org/
- SEC EDGAR: https://www.sec.gov/edgar
- Playwright: https://playwright.dev/python/

Provider capabilities and access terms are not guaranteed by this specification. Re-check official documentation at implementation time.

---

## 17. Immediate next engineering task

Do not start by implementing all modules. Build one complete vertical slice:

1. Repository and local environment.
2. React + Vite app with a basic research page.
3. FastAPI app with `/health` and `/api/v1/websites/audits`.
4. PostgreSQL connection, first Alembic migration and core project/job/source-record tables.
5. PageSpeed collector using the common collector contract.
6. PostgreSQL-backed background job worker.
7. Store raw PageSpeed response plus normalised scores.
8. Display the audit result in React.
9. Add Ollama explanation only after the stored data flow works.

This vertical slice proves the architecture before more collectors and AI modules are added.
