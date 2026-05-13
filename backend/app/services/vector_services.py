from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

stored_chunks = []
stored_index = None
document_summary = ""
def create_vector_store(chunks):
    texts = []
    for chunk in chunks:
        if isinstance(chunk, dict):
            texts.append(chunk["text"])
        else:
            texts.append(chunk)
    embedding = model.encode(texts)
    return embedding
def store_embedding(embedding):
    dimension = embedding.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embedding))

    return index
def process_chunks(chunks):
    global stored_chunks, stored_index
    embeddings = create_vector_store(chunks)
    index = store_embedding(embeddings)
    stored_chunks = chunks
    stored_index = index
    

def search_query(query, top_k=2):

    if stored_index is None:

        return ["No document uploaded yet."]

    query_embedding = model.encode([query])

    distances, indices = stored_index.search(
        np.array(query_embedding),
        top_k
    )

    results = []

    for idx in indices[0]:

        chunk = stored_chunks[idx]

        results.append(chunk)

    return results