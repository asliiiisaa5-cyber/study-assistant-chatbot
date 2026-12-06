
from backend.embeddings import model
from backend.vector_store import search_chunks
from backend.llm import generate_response


def answer_question(question):

    # Step 1: Convert question into embedding
    question_embedding = model.encode(question)

    # Step 2: Retrieve relevant PDF chunks
    results = search_chunks(question_embedding)

    # Step 3: Combine retrieved chunks
    context = "\n\n".join(results["documents"][0])

    # Step 4: Generate answer using Groq
    answer = generate_response(question, context)

    return answer
