import os
import subprocess

VIDEO_FOLDER = "uploads/videos"
AUDIO_FOLDER = "uploads/audio"

os.makedirs(AUDIO_FOLDER, exist_ok=True)


def extract_audio(video_filename: str):

    video_path = os.path.join(VIDEO_FOLDER, video_filename)

    audio_name = os.path.splitext(video_filename)[0] + ".mp3"

    audio_path = os.path.join(AUDIO_FOLDER, audio_name)

    command = [
        "ffmpeg",
        "-y",
        "-i",
        video_path,
        audio_path
    ]

    result = subprocess.run(
    command,
    capture_output=True,
    text=True
    )

    if result.returncode != 0:
        raise Exception(result.stderr)

    return audio_name