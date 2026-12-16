class RAGError(Exception):
    """Base error for this app."""

    pass


class ChunkingError(RAGError):
    """Error raised when chunking fails."""

    pass


class LLMOutputError(RAGError):
    """Error raised when LLM output is invalid."""

    pass
