from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import load_pdf


def split_pdf(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_text(text)
    return chunks


if __name__ == "__main__":
    text = load_pdf("/Users/arnavarya/Mirai/GenAi/python class 2/sample.pdf/sample.pdf")
    chunks = split_pdf(text)
    print(len(chunks))
    print(chunks[0])