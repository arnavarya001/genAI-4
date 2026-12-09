from load import load_pdf
from split import split_text
from embed import build_vector_store

def retrieve(store,question,k=3):
    results = store.similarity_search(question, k=k)
    context = ""
    for r in results:
        context += r.page_content
    return context  

if __name__ == "__main__":
    store = build_vector_store(split_text(load_pdf(("/Users/arnavarya/Mirai/GenAi/python class 2/sample.pdf/sample.pdf"))))
question = input("question:")
print(retrieve(store,question))
