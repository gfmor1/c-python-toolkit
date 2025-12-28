from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Sequence, TypeVar

T = TypeVar("T")


def normalize_name(s: str) -> str:
    """Lowercase, trim, and collapse whitespace for reliable name matching."""
    return " ".join(s.strip().lower().split())


def find_by_name_exact(items: Sequence[T], query: str, *, key=lambda x: getattr(x, "name", "")) -> List[T]:
    """Exact match after normalization."""
    q = normalize_name(query)
    if not q:
        return []
    out: List[T] = []
    for it in items:
        if normalize_name(str(key(it))) == q:
            out.append(it)
    return out


def find_by_name_fuzzy(items: Sequence[T], query: str, *, key=lambda x: getattr(x, "name", "")) -> List[T]:
    """Fuzzy match:
    1) exact normalized match, else
    2) substring match on normalized name
    """
    q = normalize_name(query)
    if not q:
        return []

    exact = find_by_name_exact(items, query, key=key)
    if exact:
        return exact

    out: List[T] = []
    for it in items:
        name = normalize_name(str(key(it)))
        if q in name:
            out.append(it)
    return out
