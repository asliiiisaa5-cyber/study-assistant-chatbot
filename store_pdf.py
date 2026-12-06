from backend.pdf_reader import extract_text
from backend.chunker import split_text
from backend.embeddings import create_embeddings
from backend.vector_store import store_chunks, collection

# Extract PDF text
text = extract_text("documents/your-file.pdf")

# Split text into chunks
chunks = split_text(text)

# Generate embeddings
embeddings = create_embeddings(chunks)

# Store everything in ChromaDB
store_chunks(chunks, embeddings)

# Check stored records
print("Total records:", collection.count())