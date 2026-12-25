from typing import Dict, Iterable, List
from src.bridge import BilingualBridge, ConceptAliasRecord


def verify_indic_coverage(
    records: Iterable[ConceptAliasRecord],
    required_langs: Iterable[str] = ("en", "hi"),
) -> Dict[str, List[str]]:
    langs = [lang.strip().lower() for lang in required_langs]
    bridge = BilingualBridge(records)
    _ = bridge
    missing_by_concept: Dict[str, List[str]] = {}

    for rec in records:
        present = {k.strip().lower() for k, v in rec.labels.items() if v and v.strip()}
        missing = [lang for lang in langs if lang not in present]
        if missing:
            missing_by_concept[rec.concept_id] = missing

    return missing_by_concept