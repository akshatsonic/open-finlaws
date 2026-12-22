# 05. Implementation Roadmap

## Phase 1: Foundation & Corpus Schema (`v0.1`)
- [x] Initialize `open-finlaws` repository and architecture documentation (`docs/`).
- [ ] Define Pydantic models & JSON Schema for Circulars, Clauses, Entity Types, and Lineage Edges (`src/models/`).
- [ ] Set up local dev environment (`pyproject.toml`, linting, pytest).
- [ ] Build golden evaluation dataset (20–30 real RBI/CERT-In Q&A pairs with expected citations).

## Phase 2: RBI & CERT-In Ingestion MVP (`v0.2`)
- [ ] Build polite index/RSS collector for **RBI Notifications & Master Directions** (DoR, DPSS, FinTech Dept).
- [ ] Build collector for **CERT-In Advisories**.
- [ ] Implement immutable raw archival (`corpus/raw/`) with SHA-256 deduplication.
- [ ] Build layout-aware PDF-to-Markdown parser preserving tables and clause numbers (`src/parser/`).

## Phase 3: Lineage Graph & Citation-Strict Agent (`v0.3`)
- [ ] Implement `AMENDS` / `SUPERSEDES` / `EFFECTIVE_DATE` extraction and status resolution.
- [ ] Set up hybrid index (PostgreSQL + `pgvector` or Qdrant) with metadata pre-filtering.
- [ ] Build citation-strict RAG agent with refusal guardrails (`src/agent/`).
- [ ] Run automated evaluation harness against golden Q&A set.

## Phase 4: Diff Alerts, API & MCP Server (`v0.4`)
- [ ] Build structured "Diff" digest generator (Engineering vs. Ops action items).
- [ ] Build Product-Spec / PRD compliance checker endpoint.
- [ ] Expose FastAPI REST endpoints and an **MCP Server** for coding agents & Slack/Jira integrations.

## Phase 5: Multi-Regulator Expansion & Web Portal (`v1.0`)
- [ ] Add collectors for **SEBI**, **IRDAI**, **FIU-IND**, and **MeitY**.
- [ ] Add private/tenant upload support for bank-shared **NPCI Operating Circulars**.
- [ ] Launch searchable Next.js web portal with timeline/lineage visualization.
