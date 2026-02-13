import sys
import os
from yt_dlp import YoutubeDL
from pydub import AudioSegment

AudioSegment.converter = r"C:\ffmpeg\ffmpeg-8.0.1-essentials_build\bin\ffmpeg.exe"
AudioSegment.ffprobe = r"C:\ffmpeg\ffmpeg-8.0.1-essentials_build\bin\ffprobe.exe"

os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\ffmpeg-8.0.1-essentials_build\bin"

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


def merge_audio(files, output_name):
    combined = AudioSegment.empty()

    for file in files:
        combined += AudioSegment.from_mp3(file)

    output_path = os.path.join("output", output_name)
    combined.export(output_path, format="mp3")

def main():
    if len(sys.argv) != 5:
        print("Usage: python <roll>.py <SingerName> <NumberOfVideos> <Duration> <OutputFile>")
        return

    try:
        singer = sys.argv[1]
        num_videos = int(sys.argv[2])
        duration = int(sys.argv[3])
        output_file = sys.argv[4]
    except:
        print("Invalid input types.")
        return

    os.makedirs("downloads", exist_ok=True)
    os.makedirs("trimmed", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    download_videos(singer, num_videos, duration)

    files = [os.path.join("downloads", f) 
        for f in os.listdir("downloads") 
        if f.endswith(".mp3")]

    merge_audio(files, output_file)


    print("Mashup created successfully!")

if __name__ == "__main__":
    main()
