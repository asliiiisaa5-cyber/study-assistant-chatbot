from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Our example sentence
sentence = "Organic Chemistry studies carbon compounds."

# Convert text into numbers
embedding = model.encode(sentence)

print("Embedding:")
print(embedding)

print("Number of dimensions:")
print(len(embedding))