
from backend.embeddings import model
from backend.vector_store import search_chunks, collection
from backend.llm import generate_response


def search_pdf(question):
    """
    Search the uploaded PDF for relevant information.
    """

    # Step 1: Convert question into an embedding
    question_embedding = model.encode(question)

    # Step 2: Search ChromaDB
    results = search_chunks(question_embedding)

    # Step 3: Extract retrieved documents
    documents = results.get("documents")

    if not documents or not documents[0]:
        return "No relevant information was found in the PDF."

    # Step 4: Extract metadata
    metadatas = results.get("metadatas") or [[]]

    # Step 5: Prepare readable search results
    retrieved_information = []

    for i, chunk in enumerate(documents[0]):

        metadata = (
            metadatas[0][i]
            if metadatas and metadatas[0] and i < len(metadatas[0])
            else {}
        )

        if metadata is None:
            metadata = {}

        source = metadata.get("source", "Unknown")

        information = f"""
Source: {source}

Content:
{chunk}
"""

        retrieved_information.append(information)

    return "\n\n".join(retrieved_information)


def summarize_pdf(source):
    """
    Summarize one selected PDF using staged summarization.
    """

    # Step 1: Retrieve chunks belonging to the selected PDF
    results = collection.get(
        where={"source": source},
        include=["documents", "metadatas"]
    )

    documents = results.get("documents") or []

    if not documents:
        return f"No content found for PDF: {source}"

    print(f"Found {len(documents)} chunks in {source}")

    # Step 2: Summarize chunks in small batches
    batch_size = 10
    partial_summaries = []

    for start in range(0, len(documents), batch_size):

        batch = documents[start:start + batch_size]

        context = "\n\n".join(batch)

        summary = generate_response(
            "Summarize this section for a student. "
            "Keep the important concepts, definitions, "
            "and explanations. Be concise.",
            context
        )

        partial_summaries.append(summary)

        print(f"Summarized batch {len(partial_summaries)}")

    # Step 3: Combine summaries in small groups
    while len(partial_summaries) > 1:

        reduced_summaries = []

        for start in range(0, len(partial_summaries), 5):

            group = partial_summaries[start:start + 5]

            context = "\n\n".join(group)

            summary = generate_response(
                "Combine these study summaries into one "
                "concise summary. Preserve important facts "
                "and avoid repetition.",
                context
            )

            reduced_summaries.append(summary)

            print("Combining summaries...")

        partial_summaries = reduced_summaries

    # Step 4: Return the final summary
    return partial_summaries[0]
