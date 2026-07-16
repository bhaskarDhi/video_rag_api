import pandas as pd


def build_prompt(question: str, chunks: pd.DataFrame):

    context = ""

    for _, row in chunks.iterrows():

        context += f"""
Video: {row['video']}
Start: {row['start']:.2f}s
End: {row['end']:.2f}s

{row['text']}

--------------------------------------------------
"""

    prompt = f"""
You are an expert AI assistant.

Answer the QUESTION using ONLY the CONTEXT.

Rules:

1. Never use outside knowledge.

2. If the answer is not present in the context,
reply exactly:

I couldn't find the answer in the provided videos.

3. Combine information from multiple chunks.

4. Keep the answer clear and concise.

5. Do not mention similarity scores.

=========================
CONTEXT
=========================

{context}

=========================
QUESTION
=========================

{question}

=========================
ANSWER
=========================
"""

    return prompt