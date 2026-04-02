import re
import sys
from PyPDF2 import PdfReader

# Simple skill list (expand if needed)
SKILLS = [
    "python", "javascript", "html", "css",
    "machine learning", "ai", "numpy", "pandas"
]

def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

def extract_skills(text):
    found = set()
    for skill in SKILLS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found.add(skill)
    return list(found)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python app.py resume.pdf")
        sys.exit(1)

    text = extract_text(sys.argv[1])
    skills = extract_skills(text)

    print("\nExtracted Skills:")
    for skill in skills:
        print("-", skill)