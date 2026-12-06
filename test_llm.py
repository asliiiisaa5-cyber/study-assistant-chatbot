
from backend.llm import generate_response

question = "What is Artificial Intelligence?"

answer = generate_response(question)

print("AI Answer:")
print(answer)
