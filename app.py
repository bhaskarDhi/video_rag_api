from fastapi import FastAPI

from api.upload import router as upload_router
from api.chat import router as chat_router
from api.progress import router as progress_router

app = FastAPI(title="Video RAG API")

app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(progress_router)