import os

from backend.pdf_reader import extract_text
from backend.chunker import split_text
from backend.embeddings import create_embeddings
from backend.vector_store import store_chunks
from backend.rag import answer_question
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow our frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://10.240.177.211:5500",
        "http://10.78.230.176:5500",
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Welcome to my PDF Chatbot!"
    }



@app.post("/ask")
def ask_question(data: Question):

    user_question = data.question

    answer = answer_question(user_question)

    return {
        "question": user_question,
        "answer": answer
    }



@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Please upload a PDF file!"}

    # Step 1: Save uploaded PDF
    os.makedirs("documents", exist_ok=True)

    pdf_path = os.path.join("documents", file.filename)

    contents = await file.read()

    with open(pdf_path, "wb") as f:
        f.write(contents)

    # Step 2: Extract PDF text
    text = extract_text(pdf_path)

    if not text.strip():
        return {"error": "No readable text found in PDF!"}

    # Step 3: Split text into chunks
    chunks = split_text(text)

    # Step 4: Generate embeddings
    embeddings = create_embeddings(chunks)

    # Step 5: Store chunks in ChromaDB
    document_id = store_chunks(
        chunks,
        embeddings,
        file.filename
    )

    return {
        "message": "PDF uploaded and processed successfully!",
        "filename": file.filename,
        "total_chunks": len(chunks),
        "document_id": document_id
    }
