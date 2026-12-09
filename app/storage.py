import os
import json
import numpy as np

DATA_DIR = "data"

os.makedirs(DATA_DIR, exist_ok=True)

CHUNKS_FILE = os.path.join(DATA_DIR, "chunks.json")
EMBEDDINGS_FILE = os.path.join(DATA_DIR, "embeddings.npy")


def save_documents(chunks, sources):
    data = {
        "chunks": chunks,
        "sources": sources
    }

    with open(CHUNKS_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_documents():
    if not os.path.exists(CHUNKS_FILE):
        return [], []

    with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["chunks"], data["sources"]


def save_embeddings(embeddings):
    np.save(EMBEDDINGS_FILE, embeddings)


def load_embeddings():
    if not os.path.exists(EMBEDDINGS_FILE):
        return None

    return np.load(EMBEDDINGS_FILE)