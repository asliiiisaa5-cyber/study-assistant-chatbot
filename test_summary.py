
from backend.tools import summarize_pdf

pdf_name = "A2SV G7 Arrays_Lists and Matrices.pdf"

print("Summarizing selected PDF...")

summary = summarize_pdf(pdf_name)

print("\nPDF SUMMARY:")
print(summary)
