import os
from yt_dlp import YoutubeDL
from pydub import AudioSegment

os.makedirs("downloads", exist_ok=True)
os.makedirs("output", exist_ok=True)

def download_videos(query, num_videos, duration):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'quiet': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
        }],
        'postprocessor_args': [
            '-t', str(duration)
        ]
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([f"ytsearch{num_videos}:{query}"])


def merge_audio(files, output_filename):
    combined = AudioSegment.empty()

    for file in files:
        audio = AudioSegment.from_file(file)
        combined += audio

    output_path = os.path.join("output", output_filename)
    combined.export(output_path, format="mp3")

    return output_path
