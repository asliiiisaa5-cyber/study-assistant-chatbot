
from backend.rag import answer_question

question = "What does Organic Chemistry study?"

answer = answer_question(question)

print("\nQuestion:")
print(question)

print("\nAI Answer:")
print(answer)
