from fastapi import APIRouter
from pydantic import BaseModel

from services.retrieval_service import retrieve
from services.prompt_service import build_prompt
from services.llm_service import generate_answer

router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
async def chat(request: ChatRequest):

    chunks = retrieve(request.question)

    if len(chunks) == 0:
        return {
            "answer": "I couldn't find the answer in the provided videos."
        }

    prompt = build_prompt(request.question, chunks)

    answer = generate_answer(prompt)

    sources = []

    for _, row in chunks.iterrows():

        sources.append({
            "video": row["video"],
            "chunk_id": row["chunk_id"],
            "start": row["start"],
            "end": row["end"],
            "similarity": round(row["similarity"], 3)
        })

    return {
        "answer": answer,
        "sources": sources
    }