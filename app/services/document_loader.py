from pathlib import Path

from app.schemas.document import Document


class DocumentLoader:

    def __init__(self, data_path: Path):
        self.data_path = data_path

    def load_documents(self) -> list[Document]:

        documents = []

        for file in self.data_path.glob("*.txt"):

            document = Document(
                filename=file.name,
                content=file.read_text(encoding="utf-8")
            )

            documents.append(document)

        return documents