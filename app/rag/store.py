from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass


TOKEN_RE = re.compile(r"[a-zA-Z0-9_]+")


def tokenize(text: str) -> list[str]:
    return [token.lower() for token in TOKEN_RE.findall(text)]


def cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    if not left or not right:
        return 0.0
    common = set(left) & set(right)
    numerator = sum(left[token] * right[token] for token in common)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if not left_norm or not right_norm:
        return 0.0
    return numerator / (left_norm * right_norm)


@dataclass(slots=True)
class DocumentChunk:
    chunk_id: str
    source: str
    text: str


class InMemoryVectorStore:
    def __init__(self) -> None:
        self._chunks: list[tuple[DocumentChunk, Counter[str]]] = []

    def add(self, chunk: DocumentChunk) -> None:
        self._chunks.append((chunk, Counter(tokenize(chunk.text))))

    def search(self, query: str, top_k: int = 4) -> list[DocumentChunk]:
        query_vector = Counter(tokenize(query))
        ranked = sorted(
            self._chunks,
            key=lambda item: cosine_similarity(query_vector, item[1]),
            reverse=True,
        )
        return [chunk for chunk, _vector in ranked[:top_k]]
