from pypdf import PdfReader

def load_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


if __name__ == "__main__":
    path = "/Users/arnavarya/Mirai/GenAi/python class 2/sample.pdf/sample.pdf"
    text = load_pdf(path)
    print(text[:300])