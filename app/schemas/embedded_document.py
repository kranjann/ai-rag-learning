from pydantic import BaseModel


class EmbeddedDocument(BaseModel):

    filename: str
    content: str
    embedding: list[float]