from backend.pdf_reader import extract_text
from backend.chunker import split_text

text = extract_text("documents/your-file.pdf")

chunks = split_text(text)

print("Total chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0])