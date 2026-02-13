from flask import Flask, render_template, request, send_file
import os
from mashup import download_videos, merge_audio

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/generate', methods=['POST'])
def generate():
    singer = request.form['singer']
    num_videos = int(request.form['num_videos'])
    duration = int(request.form['duration'])
    output_file = request.form['output_file']

    # Clear previous downloads
    if os.path.exists("downloads"):
        for f in os.listdir("downloads"):
            os.remove(os.path.join("downloads", f))

    download_videos(singer, num_videos, duration)

    files = [os.path.join("downloads", f)
             for f in os.listdir("downloads")
             if f.endswith(".mp3")]

    output_path = merge_audio(files, output_file)

    return send_file(output_path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
