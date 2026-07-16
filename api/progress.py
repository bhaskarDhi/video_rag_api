from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import asyncio

router = APIRouter()

progress = {
    "step": "Waiting..."
}


async def event_stream():

    while True:

        yield f"data: {progress['step']}\n\n"

        await asyncio.sleep(0.5)


@router.get("/progress")
async def get_progress():

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream"
    )