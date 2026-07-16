import json
import os

from services.cleaning_service import process_chunk

TRANSCRIPT_FOLDER = "uploads/transcripts"
CHUNK_FOLDER = "data/chunks"

os.makedirs(CHUNK_FOLDER, exist_ok=True)


def create_chunks(transcript_name):

    transcript_path = os.path.join(
        TRANSCRIPT_FOLDER,
        transcript_name
    )

    with open(transcript_path, "r", encoding="utf-8") as f:
        transcript = json.load(f)

    chunks = []

    chunk_id = 0

    for segment in transcript["segments"]:

        print(f"Cleaning chunk {chunk_id}")

        original_text = segment["text"]

        try:
            result = process_chunk(original_text)
        except Exception as e:
            print(f"Error processing chunk {chunk_id}: {e}")

            result = {
                "clean_text": original_text,
                "summary": "",
                "keywords": []
            }

        chunks.append({

            "chunk_id": chunk_id,

            "start": segment["start"],

            "end": segment["end"],

            "text": original_text,

            "clean_text": result.get("clean_text", original_text),

            "summary": result.get("summary", ""),

            "keywords": result.get("keywords", [])

        })

        chunk_id += 1

    output = {

        "text": transcript["text"],

        "chunks": chunks

    }

    chunk_path = os.path.join(
        CHUNK_FOLDER,
        transcript_name
    )

    with open(chunk_path, "w", encoding="utf-8") as f:

        json.dump(
            output,
            f,
            indent=4,
            ensure_ascii=False
        )

    return transcript_name