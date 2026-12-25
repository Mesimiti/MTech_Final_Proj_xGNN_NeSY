from typing import Dict, Iterable, List, Optional
from pydantic import BaseModel, Field


class ConceptAliasRecord(BaseModel):
    concept_id: str = Field(..., min_length=1)
    labels: Dict[str, str] = Field(default_factory=dict)
    aliases: Dict[str, List[str]] = Field(default_factory=dict)


class BilingualBridge:
    """Resolves language-agnostic concept IDs from EN/HI labels and aliases."""

    def __init__(self, records: Iterable[ConceptAliasRecord]) -> None:
        self._by_id: Dict[str, ConceptAliasRecord] = {}
        self._lookup: Dict[tuple[str, str], str] = {}

        for record in records:
            self._by_id[record.concept_id] = record
            for lang, label in record.labels.items():
                self._register(lang, label, record.concept_id)
            for lang, alias_list in record.aliases.items():
                for alias in alias_list:
                    self._register(lang, alias, record.concept_id)

    @staticmethod
    def _normalize(text: str) -> str:
        return " ".join(text.strip().lower().split())

    def _register(self, lang: str, surface: str, concept_id: str) -> None:
        key = (lang.strip().lower(), self._normalize(surface))
        existing = self._lookup.get(key)
        if existing is not None and existing != concept_id:
            raise ValueError(
                f"Ambiguous surface '{surface}' for lang '{lang}': {existing} vs {concept_id}"
            )
        self._lookup[key] = concept_id

    def resolve(self, surface: str, lang: str = "en") -> Optional[str]:
        return self._lookup.get((lang.strip().lower(), self._normalize(surface)))

    def label_for(self, concept_id: str, lang: str = "en", fallback_lang: str = "en") -> Optional[str]:
        record = self._by_id.get(concept_id)
        if record is None:
            return None
        lang_key = lang.strip().lower()
        if lang_key in record.labels:
            return record.labels[lang_key]
        return record.labels.get(fallback_lang.strip().lower())
