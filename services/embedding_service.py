import os
import json
import joblib
import requests
import pandas as pd

CHUNK_FOLDER = "data/chunks"
VECTOR_FOLDER = "vector_store"

os.makedirs(VECTOR_FOLDER, exist_ok=True)


def create_embedding(texts):

    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": texts
        }
    )

    response.raise_for_status()

    return response.json()["embeddings"]


def build_vector_store(chunk_file):

    chunk_path = os.path.join(
        CHUNK_FOLDER,
        chunk_file
    )

    with open(chunk_path, "r", encoding="utf-8") as f:
        content = json.load(f)

    texts = [c["text"] for c in content["chunks"]]

    embeddings = create_embedding(texts)

    records = []

    for chunk, embedding in zip(content["chunks"], embeddings):

        chunk["embedding"] = embedding

        records.append(chunk)

    df = pd.DataFrame.from_records(records)

    vector_name = os.path.splitext(chunk_file)[0] + ".joblib"

    vector_path = os.path.join(
        VECTOR_FOLDER,
        vector_name
    )

    joblib.dump(df, vector_path)

    return vector_name