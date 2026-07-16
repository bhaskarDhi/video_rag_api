from fastapi import APIRouter, UploadFile, File
import shutil
import os

from services.video_service import extract_audio
from services.whisper_service import transcribe_audio
from services.chunk_service import create_chunks
from services.embedding_service import build_vector_store

from api.progress import progress

router = APIRouter()

UPLOAD_FOLDER = "uploads/videos"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_video(file: UploadFile = File(...)):

    progress["step"] = "Uploading"

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    progress["step"] = "Extracting Audio"

    audio_name = extract_audio(file.filename)

    progress["step"] = "Transcribing"

    transcript_name = transcribe_audio(audio_name)

    progress["step"] = "Creating Chunks"

    chunk_file = create_chunks(transcript_name)

    progress["step"] = "Creating Embeddings"

    vector_file = build_vector_store(chunk_file)

    progress["step"] = "Ready"

    return {
        "status": "success",
        "video": file.filename,
        "audio": audio_name,
        "transcript": transcript_name,
        "chunks": chunk_file,
        "vector": vector_file
    }