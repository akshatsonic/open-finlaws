from datetime import date

from open_finlaws.models import (
    CircularMetadata,
    CircularRelation,
    DocumentStatus,
    DocumentType,
    EntityType,
    Regulator,
    RelationType,
)


def test_circular_metadata_with_supersession():
    circular = CircularMetadata(
        id="rbi-dpss-2025-09-pa-md",
        regulator=Regulator.RBI,
        department="DPSS",
        circular_number="RBI/DPSS/2025-26/01",
        title="Master Direction on Payment Aggregators",
        document_type=DocumentType.MASTER_DIRECTION,
        published_date=date(2025, 9, 15),
        effective_date=date(2025, 9, 15),
        status=DocumentStatus.IN_FORCE,
        domains=["payments", "kyc_aml"],
        entity_types=[EntityType.PA, EntityType.SCB],
        source_url="https://www.rbi.org.in/Scripts/NotificationUser.aspx",
        raw_sha256="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        relations=[
            CircularRelation(
                type=RelationType.SUPERSEDES,
                target_id="rbi-dpss-2020-03-pa-guidelines",
                notes="Consolidates and supersedes March 2020 PA/PG guidelines",
            )
        ],
    )

    assert circular.regulator == Regulator.RBI
    assert circular.status == DocumentStatus.IN_FORCE
    assert circular.relations[0].type == RelationType.SUPERSEDES
