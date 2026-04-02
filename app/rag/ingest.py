from __future__ import annotations

from pathlib import Path

from app.rag.store import DocumentChunk, InMemoryVectorStore


def chunk_text(text: str, source: str, chunk_size: int = 700) -> list[DocumentChunk]:
    words = text.split()
    chunks: list[DocumentChunk] = []
    for index in range(0, len(words), chunk_size):
        slice_words = words[index : index + chunk_size]
        if not slice_words:
            continue
        chunks.append(
            DocumentChunk(
                chunk_id=f"{Path(source).stem}-{index // chunk_size}",
                source=source,
                text=" ".join(slice_words),
            )
        )
    return chunks


def load_text_files(paths: list[str]) -> list[DocumentChunk]:
    chunks: list[DocumentChunk] = []
    for raw_path in paths:
        path = Path(raw_path)
        if not path.exists() or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        chunks.extend(chunk_text(text, source=raw_path))
    return chunks


def build_store(paths: list[str]) -> InMemoryVectorStore:
    store = InMemoryVectorStore()
    for chunk in load_text_files(paths):
        store.add(chunk)
    return store
