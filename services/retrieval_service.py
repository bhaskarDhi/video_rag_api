import os
import joblib
import numpy as np
import pandas as pd

from sklearn.metrics.pairwise import cosine_similarity
from services.embedding_service import create_embedding

VECTOR_FOLDER = "vector_store"


def retrieve(question, top_k=5, threshold=0.60):

    dfs = []

    # Load every vector database
    for file in os.listdir(VECTOR_FOLDER):

        if file.endswith(".joblib"):

            df = joblib.load(
                os.path.join(VECTOR_FOLDER, file)
            )

            df["video"] = file.replace(".joblib", "")

            dfs.append(df)

    if not dfs:
        return pd.DataFrame()

    df = pd.concat(dfs, ignore_index=True)

    # Create question embedding
    question_embedding = create_embedding([question])[0]

    # Calculate cosine similarity
    similarities = cosine_similarity(
        np.stack(df["embedding"]),
        [question_embedding]
    ).flatten()

    df["similarity"] = similarities

    result = (
        df[df["similarity"] >= threshold]
        .sort_values(
            "similarity",
            ascending=False
        )
        .head(top_k)
    )

    return result