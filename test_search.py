
from backend.embeddings import model
from backend.vector_store import search_chunks

# Step 1: Ask a question
question = "What does Organic Chemistry study?"

# Step 2: Convert the question into an embedding
question_embedding = model.encode(question)

# Step 3: Search ChromaDB
results = search_chunks(question_embedding)

# Step 4: Display the results
for i, chunk in enumerate(results["documents"][0]):
    print(f"\nResult {i + 1}:")
    print(chunk)
