
from flask import Flask, request, send_file, render_template
import subprocess
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    input_path = os.path.join(UPLOAD_FOLDER, "input.mp4")
    audio_path = os.path.join(UPLOAD_FOLDER, "audio.wav")
    output_path = os.path.join(UPLOAD_FOLDER, "output.mp4")

    file.save(input_path)

    # 1. Extract audio
    subprocess.call(f"ffmpeg -y -i {input_path} {audio_path}", shell=True)

    # 2. Whisper speech-to-text
    subprocess.call(f"whisper {audio_path} --model base --language English", shell=True)

    # NOTE:
    # After whisper runs, it creates a .txt transcript.
    # You can manually translate it and use TTS to create Hindi audio.

    return "Audio extracted and transcript created. Next step: translate + TTS."

if __name__ == '__main__':
    app.run(debug=True)
