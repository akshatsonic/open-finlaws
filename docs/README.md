# Open-FinLaws Documentation

**Open-FinLaws** is an open-source, AI-powered Indian fintech regulatory repository that collects, structures, versions, and indexes public circulars from Indian financial and cyber regulators—making them queryable by compliance teams, product managers, engineers, and AI coding agents with **strict, verifiable citations**.

## Documentation Index

1. [01. System Architecture](01-architecture.md) — End-to-end pipeline, core components, tech stack, and user-facing interfaces (Q&A, Diff Alerts, PRD Checker, API/MCP).
2. [02. Data Model & Regulatory Versioning](02-data-model-and-versioning.md) — Canonical circular schema, entity-type taxonomy, and the `AMENDS` / `SUPERSEDES` lineage model.
3. [03. Ingestion, Scraping Hygiene & PDF Parsing](03-ingestion-and-scraping.md) — Regulator feed priorities, polite/legal collection rules, handling the "NPCI Wall", and table-preserving PDF parsing.
4. [04. AI Agent, Citations & Guardrails](04-ai-agent-and-citations.md) — Citation-strict retrieval, refusal rules, structured diff digests, PRD/feature checking, and evaluation.
5. [05. Implementation Roadmap](05-roadmap.md) — Phased rollout from v0.1 core schema & RBI collector to v1.0 multi-regulator + MCP server.

## Core Design Principles

- **Versioned Truth over Flat RAG:** Never blend a repealed 2020 circular with an active 2025 Master Direction. Every clause tracks `status`, `effective_date`, and lineage links.
- **Verifiable Citations Only:** Every claim must cite **Regulator + Circular Number + Date + Clause/Paragraph + Official Source URL**. If context is missing or ambiguous, the agent refuses to guess.
- **Public-Only & Respectful Collection:** Poll official indices/RSS feeds at low frequency; never bypass authentication or scrape closed member portals (e.g., NPCI intranet).
- **Developer & Product First:** Built to plug into Slack, Jira, CI/CD, and AI coding agents via REST API and Model Context Protocol (MCP)—not just a legal search box.
