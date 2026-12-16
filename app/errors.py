class RAGError(Exception):
    """Base error for this app."""



class ChunkingError(RAGError):
    """Error raised when chunking fails."""



class LLMOutputError(RAGError):
    """Error raised when LLM output is invalid."""

