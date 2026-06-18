from pathlib import Path

from app.services.document_loader import DocumentLoader
from app.services.embedding_service import EmbeddingService


loader = DocumentLoader(
    data_path=Path("data")
)

documents = loader.load_documents()

embedding_service = EmbeddingService()

embedded_doc = embedding_service.embed_document(
    documents[0]
)

print(embedded_doc.filename)
print(len(embedded_doc.embedding))
print(embedded_doc.embedding[:10])