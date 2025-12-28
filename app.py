# @title 1. Initialize Tool (Run This First)

import torch
import gc

# Force clear GPU memory
gc.collect()
torch.cuda.empty_cache()

# Now run the rest of your code...
print("🧹 GPU Memory Cleared!")
# @markdown This installs OpenAI Whisper and FFmpeg. It may take 1 minute.
import os
import subprocess
from IPython.display import clear_output

# Install OpenAI Whisper
!pip install git+https://github.com/openai/whisper.git -q

# Install FFmpeg (Required for audio processing)
!sudo apt update && sudo apt install ffmpeg -y -q

clear_output()
print("✅ Tool Initialized Successfully! You can now run the Step 2.")



import whisper
from google.colab import files
from datetime import timedelta
import os

# 1. Upload the file
print("📂 Please upload your audio file (mp3, wav, m4a)...")
uploaded = files.upload()
filename = next(iter(uploaded))

# 2. Load the Whisper Model
# Using 'medium' for best balance of speed vs accuracy. Use 'large' for max accuracy.
print(f"🔄 Loading Whisper model... (This uses Google's GPU)")
model = whisper.load_model("large")

# 3. Transcribe & Translate
# task="translate" forces the output to be English, regardless of input language.
print(f"🎧 Transcribing and Translating '{filename}'... Please wait.")
result = model.transcribe(filename, task="translate")

# Reduces memory usage by reducing search complexity
# result = model.transcribe(filename, task="translate", beam_size=1, best_of=1)

# 4. Convert to SRT Format
def format_timestamp(seconds):
    td = timedelta(seconds=seconds)
    total_seconds = int(td.total_seconds())
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    secs = total_seconds % 60
    millis = int(td.microseconds / 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

srt_content = ""
for i, segment in enumerate(result['segments'], start=1):
    start = format_timestamp(segment['start'])
    end = format_timestamp(segment['end'])
    text = segment['text'].strip()
    srt_content += f"{i}\n{start} --> {end}\n{text}\n\n"

# 5. Save and Download
srt_filename = os.path.splitext(filename)[0] + ".srt"
with open(srt_filename, "w", encoding="utf-8") as f:
    f.write(srt_content)

print(f"✅ Done! Downloading {srt_filename}...")
files.download(srt_filename)
