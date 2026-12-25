from src.bridge import ConceptAliasRecord
from src.marathi_ready import verify_indic_coverage


def test_indic_coverage_detects_missing_mr():
    records = [
        ConceptAliasRecord(
            concept_id="MATH_06_RATIOS",
            labels={"en": "Ratios", "hi": "अनुपात", "mr": "गुणोत्तर"},
        ),
        ConceptAliasRecord(
            concept_id="SCI_10_OHMS_LAW",
            labels={"en": "Ohm's Law", "hi": "ओम का नियम"},
        ),
    ]
    gaps = verify_indic_coverage(records, required_langs=("en", "hi", "mr"))
    assert gaps == {"SCI_10_OHMS_LAW": ["mr"]}