# Rapid Document Conversion Tool
# PDF to Word Converter using Python

import PyPDF2
from docx import Document

def pdf_to_word(pdf_file, word_file):
    # PDF file ko read karna
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    doc = Document()

    # Har page ka text nikalna
    for page in pdf_reader.pages:
        text = page.extract_text()
        if text:
            doc.add_paragraph(text)

    # Word file me save karna
    doc.save(word_file)
    print(f"Done! {pdf_file} ko {word_file} me convert kar diya.")

# Example
# pdf_to_word("input.pdf", "output.docx")
print("Rapid Document Conversion Tool Ready!")
print("Use pdf_to_word('input.pdf', 'output.docx') to convert")
