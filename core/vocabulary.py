"""Vocabulary hints for ASR and comparison with the raw transcript."""

import unicodedata
from collections.abc import Sequence


def _comparison_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).casefold()
    # Ignore list separators and sentence punctuation, but keep symbols in terms like C++.
    return "".join(c for c in text if not c.isspace() and c not in ",、.;:!?。…\"“”")


class VocabularyHints:
    def __init__(self, words: Sequence[str] = ()):
        self.context = ", ".join(words)
        ordered = [_comparison_text(word) for word in words]
        self._terms = frozenset(filter(None, ordered))
        self._whole_list = "".join(ordered)

    def contains_term(self, text: str) -> bool:
        return _comparison_text(text) in self._terms

    def is_whole_list(self, text: str) -> bool:
        if len(self._terms) < 2:
            return False
        result = _comparison_text(text)
        if result in self._terms or len(result) != len(self._whole_list):
            return False
        if result == self._whole_list:
            return True
        # Allow a single misheard character only in a longer, multi-term list.
        return (len(self._terms) >= 3 and len(result) >= 12
                and sum(a != b for a, b in zip(result, self._whole_list)) == 1)
