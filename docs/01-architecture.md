# 01. System Architecture

## Overview

Open-FinLaws is designed as a **layered regulatory intelligence pipeline** rather than a naive "scrape PDFs + vector DB" chatbot. It separates raw archival, structural parsing, regulatory versioning, and AI retrieval so that every answer is auditable against the original regulator source.

## High-Level Pipeline

```mermaid
flowchart LR
    A["Regulator Portals & Feeds<br/>(RBI, CERT-In, SEBI, IRDAI, FIU-IND, MeitY)"] --> B["Collectors<br/>(RSS / Index Pollers)"]
    B --> C["Immutable Raw Archive<br/>(PDF/HTML + SHA-256 + Fetch Log)"]
    C --> D["Layout-Aware Parser<br/>(Tables, Annexures, Clauses -> Markdown)"]
    D --> E["Enrichment & Lineage Engine<br/>(Entity Tags, AMENDS / SUPERSEDES)"]
    E --> F["Corpus Store<br/>(Git-tracked Markdown + JSON Metadata)"]
    E --> G["Hybrid Index<br/>(Postgres/Metadata + Vector Embeddings)"]
    G --> H["Agent & API Layer<br/>(Citation-Strict RAG + Diff Engine)"]
    H --> I["Web Portal & Q&A"]
    H --> J["Structured Diff Alerts"]
    H --> K["PRD / Spec Checker"]
    H --> L["REST API & MCP Server"]
```

## Core Layers

### 1. Collection Layer (`src/collectors/`)
- **Responsibility:** Periodically check official regulator notification pages and RSS feeds for new circulars, master directions, and advisories.
- **Key Guarantees:**
  - Deduplication via URL + SHA-256 content hash.
  - Polite rate-limiting and conditional HTTP requests (`ETag` / `Last-Modified`).
  - Zero authentication bypass (publicly accessible documents only).

### 2. Raw Archive (`corpus/raw/`)
- **Responsibility:** Store untouched source PDFs/HTML alongside fetch metadata (`source_url`, `fetched_at`, `sha256`, `http_status`).
- **Why:** Regulatory audits require proving what was published and when, even if a regulator later updates or moves a URL.

### 3. Layout-Aware Parsing Layer (`src/parser/`)
- **Responsibility:** Convert complex regulatory PDFs (nested tables, annexures, footnotes, multi-column layouts) into clean, clause-numbered Markdown.
- **Why:** Indian fintech rules—such as net-worth slabs, KYC limits, and T+1 settlement timelines—are frequently defined inside tables that naive text extractors scramble.

### 4. Versioning & Enrichment Layer (`src/lineage/`)
- **Responsibility:** Extract structured metadata and build the regulatory lineage graph:
  - `regulator`, `circular_number`, `title`, `published_date`, `effective_date`
  - `domain` (`digital_lending`, `payments`, `kyc_aml`, `cybersecurity`, `outsourcing`, etc.)
  - `entity_types` (`SCB`, `NBFC`, `PA`, `PPI`, `LSP`, `AA`, `VDA_SP`, etc.)
  - `relations`: `AMENDS`, `SUPERSEDES`, `CLARIFIES`, `REPEALS`
- **Status Resolution:** Automatically marks older circulars as `superseded` or `partially_amended` when a newer Master Direction or amendment lands.

### 5. Retrieval & Agent Layer (`src/agent/` & `src/api/`)
- **Hybrid Retrieval:** Filters first by `status = in_force` (unless historical lookup is requested), `regulator`, `domain`, and `entity_type`, then runs semantic + keyword (BM25) search at the **clause/section** level.
- **Citation-Strict Synthesis:** Forces the LLM to ground every statement in retrieved clauses and return structured citations.

## Recommended Tech Stack

| Component | Recommended Choice | Rationale |
| :--- | :--- | :--- |
| **Core Language** | Python 3.11+ | Best ecosystem for PDF table parsing, scraping, and LLM orchestration |
| **API & MCP Server** | FastAPI + `mcp` Python SDK | Clean async REST endpoints + native Model Context Protocol support |
| **PDF / Table Parsing** | Docling / PyMuPDF + Vision fallback | Preserves Markdown tables, headings, and annexures |
| **Metadata & Lineage DB** | PostgreSQL (SQLite for local dev) | Relational queries for `entity_type`, `effective_date`, and lineage edges |
| **Vector Search** | `pgvector` or Qdrant | Single-infra hybrid filtering (metadata + embeddings) |
| **Corpus Storage** | Git-tracked Markdown + JSON | Human-readable, diffable, and open-source friendly |
| **Web UI (Phase 2+)** | Next.js / Tailwind | Searchable portal, diff feed, and interactive Q&A |
