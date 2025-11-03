import os
import PyPDF2

def extract_text_from_pdfs(pdf_folder):
    texts = []
    for filename in os.listdir(pdf_folder):
        if filename.lower().endswith('.pdf'):
            path = os.path.join(pdf_folder, filename)
            with open(path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = ""
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                texts.append({'filename': filename, 'text': text})
    return texts

if __name__ == "__main__":
    pdf_folder = "./bible"
    output_file = "pdf_texts.json"
    import json
    pdf_texts = extract_text_from_pdfs(pdf_folder)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(pdf_texts, f, ensure_ascii=False, indent=2)
    print(f"Extracted text from {len(pdf_texts)} PDFs and saved to {output_file}")