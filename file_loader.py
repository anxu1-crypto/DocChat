from io import BytesIO
from docx import Document
from pypdf import PdfReader

def read_pdf(data:bytes)->str:
    reader = PdfReader(BytesIO(data))
    return "\n".join((page.extract_text() or "")for page in reader.pages)

def read_docx(data:bytes)->str:
    doc = Document(BytesIO(data))
    return "\n".join(paragraph.text for paragraph in doc.paragraphs)

def read_txt(data:bytes)->str:
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("latin-1", errors=ignore)

def load_text(filename:str,data:bytes)->str:
    if filename.endswith(".txt"):
        text = read_txt(data)
    elif filename.endswith(".pdf"):
        text = read_pdf(data)
    elif filename.endswith(".docx"):
        text = read_docx(data)
    else:
        raise ValueError(f"Unsupported file type: {filename}")
    if not text.strip():
        raise ValueError(f"No readable text found in {filename}")
    return text

if __name__ == "__main__":
    demo = load_text("demo.txt", b"Chrome stores vectors")
    print(demo)