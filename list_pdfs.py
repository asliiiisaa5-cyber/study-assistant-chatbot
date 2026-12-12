
from backend.vector_store import collection

results = collection.get(
    include=["metadatas"]
)

sources = set()

for metadata in results.get("metadatas") or []:
    if metadata:
        sources.add(metadata.get("source", "Unknown"))

print("PDF FILES IN YOUR DATABASE:")

for source in sorted(sources):
    print(source)
