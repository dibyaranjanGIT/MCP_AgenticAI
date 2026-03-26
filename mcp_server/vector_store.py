from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

documents = []
index = None

def load_documents():
    global documents, index

    with open("../data/course.txt") as f:
        text = f.read()

    chunks = text.split("\n")
    documents = chunks

    embeddings = model.encode(chunks)

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))


def search(query, k=3):
    query_vec = model.encode([query])
    distances, indices = index.search(np.array(query_vec), k)

    return [documents[i] for i in indices[0]]