

from backend.agent import run_agent


# Test 1: Search PDF
print("\n========== TEST 1: SEARCH PDF ==========")

question1 = "What is a dynamic array according to my PDF?"

answer1 = run_agent(question1)

print("\nANSWER 1:")
print(answer1)


# Test 2: Summarize PDF
print("\n========== TEST 2: SUMMARIZE PDF ==========")

question2 = (
    "Summarize the PDF named "
    "A2SV G7 Arrays_Lists and Matrices.pdf"
)

answer2 = run_agent(question2)

print("\nANSWER 2:")
print(answer2)


