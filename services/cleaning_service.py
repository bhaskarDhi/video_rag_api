import json
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def process_chunk(text: str):

    prompt = f"""
You are preparing transcript chunks for a Retrieval-Augmented Generation (RAG) system.

Your task is to analyze the transcript and return ONLY valid JSON.

Return EXACTLY this structure:

{{
    "clean_text": "",
    "summary": "",
    "keywords": []
}}

Rules:

1. Correct grammar and spelling.
2. Remove filler words.
3. Do NOT invent information.
4. Preserve the original meaning.
5. Summary must be ONE sentence.
6. Keywords must contain 3-8 important words.
7. Always include ALL THREE keys.
8. Return ONLY JSON.
9. Do NOT wrap JSON inside markdown.
10. Do NOT explain anything.

Transcript:

{text}
"""

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "format": "json"
            },
            timeout=120
        )

        response.raise_for_status()

        answer = response.json()["response"].strip()

        answer = answer.replace("```json", "")
        answer = answer.replace("```", "")
        answer = answer.strip()

        result = json.loads(answer)

        return {
            "clean_text": result.get("clean_text", text),
            "summary": result.get("summary", ""),
            "keywords": result.get("keywords", [])
        }

    except Exception as e:

        print("=" * 80)
        print("Chunk cleaning failed")
        print(e)
        print(answer if 'answer' in locals() else "")
        print("=" * 80)

        return {
            "clean_text": text,
            "summary": "",
            "keywords": []
        }