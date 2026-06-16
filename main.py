from pathlib import Path

from app.services.document_loader import DocumentLoader


loader = DocumentLoader(
    data_path=Path("data")
)

documents = loader.load_documents()

for document in documents:
    print(document.filename)