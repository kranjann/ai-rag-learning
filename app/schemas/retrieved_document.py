from pydantic import BaseModel


class RetrievedDocument(BaseModel):

    filename: str
    content: str
    similarity_score: float