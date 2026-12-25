import pytest
from src.bridge import BilingualBridge, ConceptAliasRecord


def test_resolve_en_hi_and_fallback():
    bridge = BilingualBridge(
        [
            ConceptAliasRecord(
                concept_id="MATH_06_RATIOS",
                labels={"en": "Ratios", "hi": "अनुपात"},
                aliases={"en": ["ratio and proportion"], "hi": ["अनुपात और समानुपात"]},
            ),
            ConceptAliasRecord(
                concept_id="SCI_10_OHMS_LAW",
                labels={"en": "Ohm's Law"},
                aliases={"hi": ["ओम का नियम"]},
            ),
        ]
    )
    assert bridge.resolve("अनुपात", lang="hi") == "MATH_06_RATIOS"
    assert bridge.resolve("ratio and proportion", lang="en") == "MATH_06_RATIOS"
    assert bridge.resolve("ओम का नियम", lang="hi") == "SCI_10_OHMS_LAW"
    assert bridge.label_for("SCI_10_OHMS_LAW", lang="hi", fallback_lang="en") == "Ohm's Law"


def test_ambiguous_alias_raises():
    records = [
        ConceptAliasRecord(concept_id="C1", labels={"en": "Force"}),
        ConceptAliasRecord(concept_id="C2", labels={"en": "force"}),
    ]
    with pytest.raises(ValueError, match="Ambiguous"):
        BilingualBridge(records)
