# 03. Ingestion, Scraping Hygiene & PDF Parsing

## Source Priority & Rollout Tiers

| Tier | Regulator | Public Feed / Portal | Priority Domains |
| :--- | :--- | :--- | :--- |
| **Tier 1 (MVP)** | **RBI** | Notifications Index & Master Directions (`rbi.org.in`) | Digital Lending, DLG/FLDG, PA/PPI, KYC, Outsourcing |
| **Tier 1 (MVP)** | **CERT-In** | Advisories & Directives (`cert-in.org.in`) | 6-hour incident reporting, 180-day log retention |
| **Tier 2** | **SEBI** | Circulars Listing (`sebi.gov.in`) | Wealthtech, stockbroking, finfluencers, KRA |
| **Tier 2** | **IRDAI** | Circulars Portal (`irdai.gov.in`) | Insurtech, web aggregators |
| **Tier 2** | **FIU-IND** | Advisories & PMLA Updates (`fiuindia.gov.in`) | AML/STR reporting, VDA/crypto rules |
| **Tier 3** | **MeitY & SRO-FT** | MeitY Notifications, FACE (`faceofindia.org`) | DPDP Act rules, SRO fintech conduct codes |

### Handling the "NPCI Wall"
While RBI, SEBI, IRDAI, and CERT-In publish circulars openly, many critical **NPCI Operating Circulars (OCs)** (e.g., UPI operational SLAs, API deprecations, dispute rules) are distributed via closed member portals to banks and PSPs.
- **Policy:** Open-FinLaws **only** scrapes publicly accessible NPCI pages (such as public UPI circulars).
- **Enterprise Workaround:** Organizations using Open-FinLaws internally can ingest their own bank-shared NPCI circulars into a **private, tenant-isolated workspace** without polluting the public corpus.

---

## Scraping Hygiene & Legal Boundaries

Automated collection in India operates under the **IT Act (Section 43)**, copyright norms, and website Terms of Use. Every collector must follow these rules:

1. **Official Indices First:** Poll structured notification tables and RSS feeds rather than spidering entire domains.
2. **Low Frequency & Polite Headers:** Run scheduled polls (e.g., every 6–12 hours), use a clear `User-Agent` identifying the open-source project, and respect `robots.txt` and `Retry-After` headers.
3. **Never Bypass Authentication:** Do not use partner credentials, session hijacking, or CAPTCHA circumvention.
4. **Immutable Archival & Deduplication:** Compute `sha256` on every downloaded PDF/HTML. If the hash already exists in `corpus/raw/`, skip re-parsing.
5. **Attribution & Direct Links:** Always store and surface the exact `source_url` pointing back to the regulator's official portal.

---

## Layout-Aware PDF Parsing Pipeline

Regulatory PDFs frequently contain:
- Multi-page tables (e.g., KYC documentation matrices, net-worth milestones)
- Footnotes with critical exceptions
- Annexures and sample templates (e.g., Key Fact Statement format)
- Occasional scanned image PDFs (older circulars)

### Parsing Steps
1. **Text vs. Scan Detection:** Check if PDF pages contain selectable text; route scanned pages to OCR / Vision-LLM extraction.
2. **Structure Extraction:** Convert headings, numbered clauses (`1.`, `1.1`, `(a)`), and tables into clean Markdown using a layout-aware parser (e.g., Docling / PyMuPDF).
3. **Table Validation:** Verify that extracted Markdown tables preserve column headers and row counts; flag malformed tables for vision-model re-extraction.
4. **Lineage Candidate Extraction:** Scan the circular's opening paragraphs (typically *"In supersession of..."*, *"Please refer to circular dated..."*, *"Paragraph X is amended to read as..."*) to propose `AMENDS` / `SUPERSEDES` edges for automated or human-in-the-loop review.
