# Open-FinLaws Roadmap

**Goal:** Build and operate an open-source, cloud-hosted **Indian Fintech Regulatory Platform**—searchable by any fintech, product team, engineer, or AI agent—backed by automated regulatory ingestion, versioned lineage (`AMENDS` / `SUPERSEDES`), and strict verifiable citations.

---

## Phase 1: Foundation & Core Schema (`v0.1`) — *In Progress*
- [x] Initialize `open-finlaws` GitHub repository and architecture documentation (`docs/`).
- [x] Define canonical Pydantic models for circulars, entity taxonomy (`PA`, `NBFC`, `LSP`, `SCB`, `PPI`, `TPAP`, etc.), and lineage relations (`src/open_finlaws/models/circular.py`).
- [ ] Set up local Python virtual environment, `pytest`, and `ruff` CI workflow (`.github/workflows/ci.yml`).
- [ ] Create a golden evaluation dataset (`tests/evals/`) of 25–30 real RBI & CERT-In Q&A pairs (including supersession traps, table lookups, entity-scoping traps, and abstention tests).

---

## Phase 2: Automated Ingestion & Parsing Pipeline (`v0.2`)
- [ ] Build polite index/RSS collectors (`src/open_finlaws/collectors/`):
  - **RBI** Notifications & Master Directions (DoR, DPSS, FinTech Dept)
  - **CERT-In** Advisories & Directives
- [ ] Implement immutable raw archival (`SHA-256` deduplication + fetch logs) supporting local disk and **S3 / Cloudflare R2** object storage.
- [ ] Build layout-aware PDF-to-Markdown parser (`src/open_finlaws/parser/`) preserving nested tables, annexures, footnotes, and clause numbering (with OCR/vision fallback for scanned PDFs).
- [ ] Set up scheduled **GitHub Actions / cloud worker** cron (every 6–12 hours) to ingest new circulars automatically.

---

## Phase 3: Lineage Graph & Cloud Hybrid Index (`v0.3`)
- [ ] Build regulatory lineage engine (`src/open_finlaws/lineage/`) to detect `AMENDS`, `SUPERSEDES`, `CLARIFIES`, and `REPEALS` references and resolve `in_force` vs. `superseded` status.
- [ ] Provision managed **PostgreSQL + `pgvector`** (e.g., Supabase / Neon) for structured metadata, full-text search (BM25), lineage edges, and clause-level vector embeddings.
- [ ] Implement hybrid search combining metadata pre-filtering (`status=in_force`, `regulator`, `entity_type`, `domain`) with semantic + keyword ranking.

---

## Phase 4: Citation-Strict AI Agent & Public API (`v0.4`)
- [ ] Build FastAPI backend (`src/open_finlaws/api/`) with endpoints for search, circular detail + lineage, Q&A, and recent diffs.
- [ ] Build citation-strict Q&A agent (`src/open_finlaws/agent/`) requiring **Regulator + Circular No. + Date + Clause + Official URL** for every claim, with explicit refusal when context is missing or gated.
- [ ] Add **Structured Diff Alerts** (what changed, affected entity types, deadlines, Engineering vs. Ops action items).
- [ ] Add **Product-Spec / PRD Checker** endpoint to flag applicable circulars and mandatory controls for a proposed feature flow.
- [ ] Expose a hosted **MCP Server** so fintechs can connect `open-finlaws` to Slack, Jira, and AI coding agents.
- [ ] Gate prompt/parser changes on the golden evaluation suite.

---

## Phase 5: Public Web Platform Launch (`v0.5`)
- [ ] Build and deploy **Next.js Web Portal** (`web/`, hosted on Vercel / Cloudflare Pages):
  - Instant regulatory search with Regulator, Entity Type, Domain, and Status filters
  - Citation-backed AI Q&A interface with side-by-side source clause & PDF viewer
  - Public Regulatory Diff Feed (with RSS / email / Slack webhook subscriptions)
  - Interactive PRD / Feature Spec Checker
- [ ] Deploy backend API & scheduled ingestion workers to cloud hosting (Fly.io / Railway / Cloud Run).
- [ ] Add clear *"Research & triage assistant — not formal legal advice"* guardrails across all UI and API responses.

---

## Phase 6: Multi-Regulator Expansion & Private Workspaces (`v1.0`)
- [ ] Add public collectors for **SEBI**, **IRDAI**, **FIU-IND**, **MeitY**, and **SRO-FT (FACE)**.
- [ ] Add authenticated **multi-tenant private workspaces** so regulated entities and fintechs can securely upload bank-shared **NPCI Operating Circulars** into an isolated index alongside the public corpus.
- [ ] Add visual regulatory timeline & amendment graph explorer in the web UI.
