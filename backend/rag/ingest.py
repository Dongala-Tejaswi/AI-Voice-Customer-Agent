from pathlib import Path
import uuid

from pypdf import PdfReader
from pypdf.errors import PdfReadError

from rag.embeddings import collection
from rag.splitter import split_text

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
KNOWLEDGE_BASE = PROJECT_ROOT / "knowledge_base"


def read_document(path: Path) -> str:
    if path.suffix.lower() == ".txt":
        return path.read_text(encoding="utf-8")

    try:
        reader = PdfReader(str(path))
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        if text.strip():
            return text
    except (PdfReadError, Exception):
        pass

    return path.read_text(encoding="utf-8", errors="ignore")


def ingest_file(file_path: Path):
    print(f"Reading {file_path.name}...")
    text = read_document(file_path)

    if not text.strip():
        print(f"Skipping empty file: {file_path.name}")
        return

    chunks = split_text(text)

    for chunk in chunks:
        collection.add(
            ids=[str(uuid.uuid4())],
            documents=[chunk],
            metadatas=[{"source": file_path.name}],
        )

    print(f"{file_path.name} -> {len(chunks)} chunks added.")


def ingest_all():
    patterns = ("*.pdf", "*.txt")
    files = []
    for pattern in patterns:
        files.extend(KNOWLEDGE_BASE.glob(pattern))

    if not files:
        print(f"No documents found in {KNOWLEDGE_BASE}")
        return

    for file_path in sorted(files):
        ingest_file(file_path)


if __name__ == "__main__":
    ingest_all()
