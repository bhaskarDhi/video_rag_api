import whisper
import os
import json

AUDIO_FOLDER = "uploads/audio"
TRANSCRIPT_FOLDER = "uploads/transcripts"

os.makedirs(TRANSCRIPT_FOLDER, exist_ok=True)

# Load once when the application starts
model = whisper.load_model("base")


def transcribe_audio(audio_name: str):

    audio_path = os.path.join(AUDIO_FOLDER, audio_name)

    result = model.transcribe(
        audio_path,
        language="hi",
        task="translate",
        word_timestamps=False
    )

    transcript_name = os.path.splitext(audio_name)[0] + ".json"

    transcript_path = os.path.join(
        TRANSCRIPT_FOLDER,
        transcript_name
    )

    with open(transcript_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    return transcript_name