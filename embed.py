from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from split import split_pdf

load_dotenv("keys.env")


def build_vector_store(pdf_path):
    text = load_pdf(pdf_path)
    chunks = split_pdf(text)

    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vector_store = InMemoryVectorStore(embedding=embeddings)
    vector_store.add_texts(chunks)
    return vector_store


if __name__ == "__main__":
    vector_store = build_vector_store(
        "/Users/arnavarya/Mirai/GenAi/python class 2/sample.pdf/sample.pdf"
    )

    results = vector_store.similarity_search("What is this document about?", k=1)
    print(results[0].page_content)
    