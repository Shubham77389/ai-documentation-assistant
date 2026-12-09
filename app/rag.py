from sentence_transformers import SentenceTransformer
import numpy as np
from app.pdf_loader import read_pdf
from app.ai import answer_from_context
from app.storage import (
    save_documents,
    load_documents,
    save_embeddings,
    load_embeddings
)

model = SentenceTransformer("all-MiniLM-L6-v2")
document_chunks = []
document_embeddings = None
document_sources = []

def split_text(text, chunk_size=500):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


def create_embeddings(chunks):
    return model.encode(chunks)

def load_document(text, source):
    global document_chunks
    global document_embeddings
    global document_sources

    new_chunks = split_text(text)
    new_embeddings = create_embeddings(new_chunks)

    document_chunks.extend(new_chunks)
    document_sources.extend([source] * len(new_chunks))

    if document_embeddings is None:
        document_embeddings = new_embeddings
    else:
        document_embeddings = np.vstack(
            [document_embeddings, new_embeddings]
        )

    save_documents(document_chunks, document_sources)
    save_embeddings(document_embeddings)

def search_chunks(question, chunks, embeddings, top_k=3):
    question_embedding = model.encode([question])[0]

    similarities = np.dot(embeddings, question_embedding) / (
        np.linalg.norm(embeddings, axis=1)
        * np.linalg.norm(question_embedding)
    )

    best_indices = np.argsort(similarities)[::-1][:top_k]

    return [
        (chunks[i], document_sources[i])
        for i in best_indices
    ]


def ask_document(question):
    if not document_chunks or document_embeddings is None:
        return {
            "answer": "No document has been uploaded yet.",
            "sources": []
        }

    results = search_chunks(
        question,
        document_chunks,
        document_embeddings
    )

    relevant_chunks = [result[0] for result in results]
    sources = list(set(result[1] for result in results))

    context = "\n\n".join(relevant_chunks)

    answer = answer_from_context(
        question,
        context
    )

    return {
        "answer": answer,
        "sources": sources
    }

def clear_documents():
    global document_chunks
    global document_embeddings
    global document_sources

    document_chunks = []
    document_embeddings = None
    document_sources = []
document_chunks, document_sources = load_documents()
document_embeddings = load_embeddings()