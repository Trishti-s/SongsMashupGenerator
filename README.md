# Mashup WebApp

## Methodology
> 1. User inputs singer name, number of videos, duration of each video, and uploads an audio file via the web form.
> 2. Backend downloads videos using Python functions and converts them to audio.
> 3. Cut first Y seconds from each audio and merge all audios into a single output file.
> 4. Final mashup audio is generated and returned to the user (or sent via email).

## Input
  - singer_name: name of the singer whose videos are to be downloaded.
  - number_of_videos: number of videos to fetch.
  - audio_duration: duration (in seconds) to cut from each video/audio.
  - audio_file: audio file uploaded by the user (for web version).
  - email_id: user's email (for web version to send the result).

## Output
  - mashup_audio: final output combining all audios as per input.

## Screenshot of interface
<img width="300" height="300" alt="image" src="https://github.com/user-attachments/assets/c6bc1a5f-ac75-4cf6-83e4-caa0c950d4ed" />

  
