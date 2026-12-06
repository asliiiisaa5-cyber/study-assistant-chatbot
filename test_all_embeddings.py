from backend.pdf_reader import extract_text
from backend.chunker import split_text
from backend.embeddings import create_embeddings

# Extract PDF text
text = extract_text("documents/your-file.pdf")

# Split text into chunks
chunks = split_text(text)

# Generate embeddings
embeddings = create_embeddings(chunks)

print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))
print("Dimensions:", len(embeddings[0]))