# 04. AI Agent, Citations & Guardrails

## Core Principle: Verifiable Research Assistant, Not Legal Advice

Compliance and engineering teams will abandon an AI tool the moment it hallucinates a circular number or misstates a threshold. Open-FinLaws enforces **strict grounding** and explicit uncertainty handling.

---

## 1. Citation-Strict Q&A Contract

Every agent response must follow a strict output contract:
- **Scoped Query:** Identify the user's `entity_type` (e.g., `PA`, `LSP`, `NBFC`) and `domain` before answering—or ask/state assumptions explicitly if unspecified.
- **Active-Law Filter:** Retrieve only `status: in_force` (and `partially_amended` with amendment notes) unless the user asks for historical context.
- **Mandatory Inline Citations:** Every regulatory claim must include:
  - **Regulator** (e.g., `RBI`)
  - **Circular Number & Date** (e.g., `RBI/2025-26/XX dated 15 Sep 2025`)
  - **Section / Clause / Annexure** (e.g., `Para 4.2(b)`)
  - **Direct Official URL**
- **Refusal Policy:** If no retrieved clause directly supports an answer—or if the answer likely lives in a gated NPCI Operating Circular not in the public corpus—the agent **must explicitly state what is missing** rather than extrapolating.
- **Disclaimer:** Every interface displays a clear *"Research and triage assistant only — not formal legal advice"* notice.

---

## 2. Proactive Workflows Beyond Chat

### A. Structured "Diff" Alerts
Whenever a new circular is ingested, an automated summarization pipeline generates a structured digest:
- **What Changed:** Concise summary + side-by-side diff if it amends an existing clause.
- **Who Is Affected:** Exact `entity_types` impacted.
- **Deadlines:** Effective date and compliance/migration milestones.
- **Action Items by Team:**
  - *Engineering:* e.g., API changes, data retention, RASP/app-versioning, KFS screen updates.
  - *Operations / Compliance:* e.g., escrow reconciliation, CIMS registration, GRO escalation.

### B. Product-Spec / PRD Checker
Product managers and engineers can submit a feature description or PRD (e.g., *"We want to auto-debit ₹15,000 monthly via UPI"* or *"We are an LSP collecting user contacts for underwriting"*), and the agent:
1. Maps the flow to applicable regulatory domains.
2. Flags hard prohibitions (e.g., scraping contacts under RBI Digital Lending Guidelines).
3. Lists mandatory UX/operational controls (e.g., KFS with APR, cooling-off period, pre-debit notification).

### C. Developer API & MCP Server
Expose the corpus and tools over a **REST API** and **Model Context Protocol (MCP)** server:
- `search_circulars(query, regulator, entity_type, status="in_force")`
- `get_circular(circular_id, include_lineage=True)`
- `get_recent_diffs(since_date, domain, entity_type)`
- `check_product_spec(spec_text, entity_type)`

This allows teams to plug `open-finlaws` directly into Slack bots, Jira triage, or AI coding assistants.

---

## 3. Evaluation Harness

Before shipping prompt or parser changes, run an automated golden evaluation suite (`tests/evals/`) covering:
- **Supersession traps:** Questions where an old 2020 rule conflicts with a 2025 update.
- **Table lookups:** Exact net-worth, transaction limit, or retention-day queries.
- **Entity-scoping traps:** Asking whether a Bank-only rule applies to an LSP or PA.
- **Abstention tests:** Queries about closed NPCI circulars or non-existent rules to verify the agent refuses instead of hallucinating.
