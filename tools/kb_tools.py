"""Simple keyword KB search over markdown articles."""

from __future__ import annotations
from typing import List, Tuple
from config import KB_DIR


def search_kb(query: str, limit: int = 5) -> List[Tuple[str, int, str]]:
    KB_DIR.mkdir(parents=True, exist_ok=True)
    terms = [t.lower() for t in query.split() if len(t) > 2]
    scored = []
    for path in KB_DIR.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        low = text.lower()
        score = sum(low.count(t) for t in terms)
        if score:
            scored.append((path.name, score, text[:400]))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:limit]
