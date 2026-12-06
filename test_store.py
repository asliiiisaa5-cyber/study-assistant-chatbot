
from backend.embeddings import create_embeddings
from backend.vector_store import store_chunks

chunks = [
    "Organic chemistry studies carbon compounds.",
    "Hydrocarbons contain carbon and hydrogen."
]

embeddings = create_embeddings(chunks)

document_id = store_chunks(
    chunks,
    embeddings,
    "test_chemistry.pdf"
)

print("Document ID:", document_id)
