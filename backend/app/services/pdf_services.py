import fitz

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    global text
    text = ""
    
    for page in doc:
        text += page.get_text()
    
    return text
def chunk_text(text, chunk_size =500):

    chunks = []
    for i in range(0,len(text),chunk_size):
        chunk = text[i:i+chunk_size]
        chunks.append(chunk)

    return chunks