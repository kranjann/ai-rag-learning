from sentence_transformers import (
    SentenceTransformer
)

from app.schemas.document import Document
from app.schemas.embedded_document import (
    EmbeddedDocument
)


class EmbeddingService:

    def __init__(self):

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def embed_document(
        self,
        document: Document
    ) -> EmbeddedDocument:

        embedding = self.model.encode(
            document.content
        )

        return EmbeddedDocument(
            filename=document.filename,
            content=document.content,
            embedding=embedding.tolist()
        )