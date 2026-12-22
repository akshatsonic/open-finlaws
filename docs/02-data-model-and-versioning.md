# 02. Data Model & Regulatory Versioning

## Why Flat Chunking Fails

In financial regulation, **time and supersession matter more than semantic similarity**:
- A 2020 circular on Payment Aggregators and a September 2025 Master Direction will share nearly identical vocabulary.
- A naive vector database will retrieve both and let the LLM blend outdated net-worth or KYC thresholds with current law.

Open-FinLaws solves this by storing every circular as a **versioned, entity-scoped record** with explicit lineage edges.

---

## Canonical Circular Metadata Schema

Each ingested circular produces a metadata record (`metadata.json` or DB row) paired with a structured `content.md` file:

```json
{
  "id": "rbi-dor-2025-09-pa-md",
  "regulator": "RBI",
  "department": "DPSS",
  "circular_number": "RBI/DPSS/2025-26/XX",
  "title": "Master Direction on Payment Aggregators",
  "document_type": "master_direction",
  "published_date": "2025-09-15",
  "effective_date": "2025-09-15",
  "status": "in_force",
  "domains": ["payments", "kyc_aml"],
  "entity_types": ["PA", "BANK"],
  "source_url": "https://www.rbi.org.in/...",
  "raw_sha256": "e3b0c44298fc1c149afbf4c8996fb924...",
  "relations": [
    {
      "type": "SUPERSEDES",
      "target_id": "rbi-dpss-2020-03-pa-guidelines",
      "notes": "Consolidates and supersedes March 2020 PA/PG guidelines"
    }
  ]
}
```

### Document Status Lifecycle

| Status | Meaning | Default Search Behavior |
| :--- | :--- | :--- |
| `in_force` | Currently active and binding | **Included** by default |
| `partially_amended` | Active, but specific clauses were modified by a later circular | **Included** with amendment warning & link |
| `superseded` | Replaced by a newer Master Direction or consolidated circular | **Excluded** unless `include_historical=true` |
| `repealed` | Explicitly withdrawn | **Excluded** unless `include_historical=true` |
| `draft` | Consultation paper / draft guidelines (not yet binding) | **Excluded** by default (`draft=true` to view) |

---

## Entity-Type Taxonomy

Regulations apply differently depending on the license or role in the stack. Every circular and clause is tagged with one or more canonical entity codes:

| Code | Entity Type | Examples |
| :--- | :--- | :--- |
| `SCB` | Scheduled Commercial Bank | HDFC, ICICI, SBI |
| `NBFC` | Non-Banking Financial Company | Lending NBFCs, NBFC-P2P, NBFC-AA |
| `PA` | Payment Aggregator / Gateway | Online & offline PAs |
| `PPI` | Prepaid Payment Instrument Issuer | Wallets, prepaid cards |
| `LSP` | Lending Service Provider | Fintech loan origination / collection partners |
| `TPAP` | Third-Party Application Provider | UPI apps |
| `TSP` | Technology Service Provider | Cloud, KYC, core-banking vendors to REs |
| `VDA_SP` | Virtual Digital Asset Service Provider | Crypto exchanges / custodians (FIU-IND) |
| `SEBI_INT` | SEBI Intermediaries | Brokers, RIAs, MFD platforms |
| `IRDAI_INT` | IRDAI Intermediaries | Insurtechs, web aggregators |
| `ALL_RE` | All Regulated Entities | Broad RBI/CERT-In/PMLA mandates |

---

## Clause-Level Chunking & Indexing

Instead of arbitrary 500-token sliding windows, documents are split along **structural boundaries**:
1. `circular_id` + `section_path` (e.g., `Section 4 > 4.2 Escrow Account > Clause (b)`)
2. Complete Markdown tables are kept intact as single chunks (never split mid-row).
3. Each chunk inherits the parent's `regulator`, `entity_types`, `status`, and `effective_date`, enabling exact pre-filtering before vector ranking.
