from dataclasses import dataclass

from app.errors import ChunkingError


@dataclass
class Chunk:
    doc_id: str
    page: int
    text: str

def chunk_text(
    text: str, doc_id: str, page: int, size: int, overlap: int
) -> list[Chunk]:
    """
    Splits the given text into chunks of specified size with overlap.

    Args:
        text (str): The text to be chunked.
        doc_id (str): The document ID associated with the text.
        page (int): The page number of the document.
        size (int): The maximum size of each chunk.
        overlap (int): The number of overlapping characters between chunks.

    Returns:
        list[Chunk]: A list of Chunk objects containing the chunked text.
    """
    try:
        if overlap >= size:
            raise ChunkingError("Overlap must be smaller than chunk size.")
    except ChunkingError as e:
        print(f"ChunkingError: {e}")
        return []
    step = size - overlap
    chunks = []
    for start in range(0, len(text), step):
        piece = text[start : start + size]
        chunks.append(Chunk(doc_id=doc_id, page=page, text=piece))
        if start + size >= len(text):
            break
    return chunks


if __name__ == "__main__":
    c = Chunk(doc_id="hr_policy.pdf", page=3, text="Leave policy is...")
    print(c)
    print(c.page)
    piece = chunk_text("abcdefghij", "test.pdf", 1, 4, 1)
    for pieces in piece:
        print(pieces)
