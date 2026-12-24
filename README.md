# Open-FinLaws

> **An open-source, versioned repository of Indian fintech regulatory circulars with an AI research agent that provides strict, verifiable citations.**

Indian fintechs operate across a fragmented regulatory landscape—**RBI, NPCI, SEBI, IRDAI, FIU-IND, MeitY, CERT-In**, and **SROs (like FACE)**. Even non-licensed fintechs (LSPs, TSPs) are bound through their partner banks and NBFCs.

**Open-FinLaws** solves the failure modes of naive "scrape PDFs + RAG" tools by tracking **regulatory versioning (`AMENDS` / `SUPERSEDES`)**, preserving **complex PDF tables**, scoping rules by **entity type**, and enforcing **clause-level citations**.

---

## Documentation & Roadmap

- [ROADMAP.md](ROADMAP.md) — Phased plan from core schema to the hosted public platform
- [docs/README.md](docs/README.md) — Documentation index:
  - [01. System Architecture](docs/01-architecture.md)
  - [02. Data Model & Regulatory Versioning](docs/02-data-model-and-versioning.md)
  - [03. Ingestion, Scraping Hygiene & PDF Parsing](docs/03-ingestion-and-scraping.md)
  - [04. AI Agent, Citations & Guardrails](docs/04-ai-agent-and-citations.md)

## Repository Structure

```text
open-finlaws/
├── docs/                   # Architecture, data model, scraping & AI specs
├── corpus/
│   ├── raw/                # Immutable source PDFs/HTML + SHA-256 logs
│   └── structured/         # Parsed Markdown + metadata.json per circular
├── src/open_finlaws/
│   ├── models/             # Canonical Pydantic schemas & entity taxonomy
│   ├── collectors/         # Polite RSS/index pollers (RBI, CERT-In, SEBI, etc.)
│   ├── parser/             # Layout-aware PDF/table -> Markdown parser
│   ├── lineage/            # AMENDS / SUPERSEDES graph & status resolution
│   ├── agent/              # Citation-strict Q&A, diff alerts, PRD checker
│   └── api/                # FastAPI & MCP server endpoints
└── tests/                  # Unit tests & golden regulatory eval suite
```

## Disclaimer

Open-FinLaws is a **research, monitoring, and compliance-triage assistant**. It does **not** constitute formal legal advice. Always verify critical compliance decisions against the linked official regulator circular and with qualified legal counsel.
