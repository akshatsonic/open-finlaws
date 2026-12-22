"""Canonical data models for regulatory circulars, entities, and lineage."""

from datetime import date
from enum import Enum
from pydantic import BaseModel, Field, HttpUrl


class Regulator(str, Enum):
    RBI = "RBI"
    NPCI = "NPCI"
    SEBI = "SEBI"
    IRDAI = "IRDAI"
    FIU_IND = "FIU-IND"
    MEITY = "MeitY"
    CERT_IN = "CERT-In"
    SRO_FT = "SRO-FT"


class DocumentType(str, Enum):
    MASTER_DIRECTION = "master_direction"
    CIRCULAR = "circular"
    NOTIFICATION = "notification"
    ADVISORY = "advisory"
    GUIDELINE = "guideline"
    PRESS_RELEASE = "press_release"


class DocumentStatus(str, Enum):
    IN_FORCE = "in_force"
    PARTIALLY_AMENDED = "partially_amended"
    SUPERSEDED = "superseded"
    REPEALED = "repealed"
    DRAFT = "draft"


class EntityType(str, Enum):
    SCB = "SCB"
    NBFC = "NBFC"
    PA = "PA"
    PPI = "PPI"
    LSP = "LSP"
    TPAP = "TPAP"
    TSP = "TSP"
    VDA_SP = "VDA_SP"
    SEBI_INT = "SEBI_INT"
    IRDAI_INT = "IRDAI_INT"
    ALL_RE = "ALL_RE"


class RelationType(str, Enum):
    AMENDS = "AMENDS"
    SUPERSEDES = "SUPERSEDES"
    CLARIFIES = "CLARIFIES"
    REPEALS = "REPEALS"


class CircularRelation(BaseModel):
    """Directed lineage edge from this circular to an existing circular."""

    type: RelationType
    target_id: str
    notes: str | None = None


class CircularMetadata(BaseModel):
    """Canonical metadata record for a regulatory circular."""

    id: str = Field(..., description="Unique slug, e.g. 'rbi-dpss-2025-09-pa-md'")
    regulator: Regulator
    department: str | None = None
    circular_number: str
    title: str
    document_type: DocumentType
    published_date: date
    effective_date: date | None = None
    status: DocumentStatus = DocumentStatus.IN_FORCE
    domains: list[str] = Field(default_factory=list)
    entity_types: list[EntityType] = Field(default_factory=list)
    source_url: HttpUrl
    raw_sha256: str
    relations: list[CircularRelation] = Field(default_factory=list)


class CircularClause(BaseModel):
    """Structural clause or table chunk extracted from a circular."""

    circular_id: str
    section_path: str = Field(..., description="e.g. 'Section 4 > 4.2 Escrow > Clause (b)'")
    text: str
    contains_table: bool = False
