from pydantic import BaseModel, Field, field_validator

from .errors import LLMOutputError


class AskRequest(BaseModel):
    question: str
    top_k: int = Field(default=5, ge=1, le=20)

    @field_validator("question")
    @classmethod
    def not_blank(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("question cannot be empty")
        return v          # whatever you return is what gets saved

class Citation(BaseModel):
    doc_id: str
    page: int
    quote: str

class Answer(BaseModel):
    text: str
    citations: list[Citation]

def parse_answer(raw: str) -> Answer:
    """
    Parses a JSON string into an Answer object.

    Args:
        raw (str): The JSON string to be parsed.

    Returns:
        Answer: An Answer object containing the parsed data.
    """
    return Answer.model_validate_json(raw)  # JSON string → checked object

if __name__ == "__main__":
    input1 = '{"text": "20 days", "citations": [{"doc_id": "hr.pdf", "page": 3, "quote": "20 days of leave"}]}'
    input2 = '{"text": "20 days", "citations": [{"doc_id": "hr.pdf", "quote": "20 days of leave"}]}'
    for raw in [input1, input2]:
        print(f"raw: {raw}")
        try:
            a = parse_answer(raw)
            print(a)
            print(a.text)
            for citation in a.citations:
                print(citation.doc_id, citation.page, citation.quote)
        except ValueError as e:
            raise LLMOutputError(f"Invalid LLM output: {e}") from e
    

  