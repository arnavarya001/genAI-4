
from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import load_pdf

def split_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=100,
        chunk_overlap=20
    )

    chunks = splitter.create_documents([text])
    return chunks


if __name__ == "__main__":
     text = load_pdf("/Users/arnavarya/Mirai/GenAi/python class 2/sample.pdf/sample.pdf")
    chunks = split_text(text)

    print("Total chunks:", len(chunks))
    print(chunks[0].page_content)



