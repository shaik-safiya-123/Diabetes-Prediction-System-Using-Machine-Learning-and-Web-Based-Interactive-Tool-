import docx
import pdfplumber
import sys

def extract_docx(filepath):
    print(f"--- Extracting {filepath} ---")
    try:
        doc = docx.Document(filepath)
        for i, para in enumerate(doc.paragraphs):
            if para.text.strip():
                print(para.text)
            if i > 50:
                print("... truncated ...")
                break
    except Exception as e:
        print(f"Error reading docx: {e}")

def extract_pdf(filepath):
    print(f"\n--- Extracting {filepath} ---")
    try:
        with pdfplumber.open(filepath) as pdf:
            for i, page in enumerate(pdf.pages):
                if i >= 5: # Just first 5 pages for structure
                    print("... truncated ...")
                    break
                text = page.extract_text()
                if text:
                    print(f"Page {i+1}:\n{text}\n")
    except Exception as e:
        print(f"Error reading pdf: {e}")

if __name__ == "__main__":
    extract_docx("B.TECH PROJECT REPORT GUIDELINES.docx")
    extract_pdf("Team 7 Logbook.pdf")
