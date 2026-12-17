import pytest

from app.errors import ChunkingError
from app.models import chunk_text


def test_basic_chunking():
    chunks = chunk_text("abcdefghij", "t.pdf", 1, 4, 1)
    assert [c.text for c in chunks] == ["abcd", "defg", "ghij"]


def test_overlap_too_big():
    with pytest.raises(ChunkingError):
        chunk_text("abc", "t.pdf", 1, 4, 4)


def test_exact_fit():
    chunks = chunk_text("abcdefgh", "t.pdf", 1, 4, 0)
    assert [c.text for c in chunks] == ["abcd", "efgh"]


def test_small_text():
    chunks = chunk_text("abc", "t.pdf", 1, 4, 1)
    assert [c.text for c in chunks] == ["abc"]


def test_empty_text():
    chunks = chunk_text("", "t.pdf", 1, 4, 1)
    assert chunks == []


@pytest.mark.parametrize(
    "text, size, overlap, expected",
    [
        ("", 4, 1, 0),  # empty text → no chunks
        ("abc", 4, 1, 1),  # shorter than size → 1 chunk
        ("abcdefghij", 4, 1, 3),
        ("abcdefghij", 5, 0, 2),  # no overlap
    ],
)
def test_chunk_count(text, size, overlap, expected):
    assert len(chunk_text(text, "t.pdf", 1, size, overlap)) == expected


def test_chunks_keep_doc_and_page():
    chunks = chunk_text("abcdefghij", "hr.pdf", 7, 4, 1)
    assert all(c.doc_id == "hr.pdf" and c.page == 7 for c in chunks)
