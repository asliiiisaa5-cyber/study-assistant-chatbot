
import chromadb
import uuid

# Create a ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create a collection
collection = client.get_or_create_collection(
    name="organic_chemistry"
)

print("Collection created successfully!")


# Function 1: Store PDF chunks and embeddings
def store_chunks(chunks, embeddings, source):

    # Generate a unique document ID
    document_id = str(uuid.uuid4())

    # Generate unique IDs for every chunk
    ids = [
        f"{document_id}_{i}"
        for i in range(len(chunks))
    ]

    # Create metadata for every chunk
    metadatas = [
        {
            "source": source,
            "chunk_index": i
        }
        for i in range(len(chunks))
    ]

    # Store everything in ChromaDB
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print("Chunks stored successfully!")

    return document_id


# Function 2: Search for relevant chunks
def search_chunks(question_embedding, n_results=3):

    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=n_results
    )

    return results

