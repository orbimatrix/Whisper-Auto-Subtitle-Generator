# 🎙️ Whisper Auto-Subtitle Generator (Colab)

A simple, free, and powerful tool to generate English subtitles (`.srt`) from audio in any language (Urdu, Hindi, etc.) using OpenAI's Whisper model on Google Colab.

## 🚀 Features
* **Zero Cost:** Runs entirely on Google Colab's free tier.
* **Auto-Translation:** Automatically translates spoken audio (Urdu, Hindi, etc.) into **English** subtitles.
* **SRT Export:** Generates a perfectly formatted `.srt` file ready for YouTube, Premiere Pro, or CapCut.
* **High Accuracy:** Uses OpenAI's `medium` model by default (far better than standard free tools).
* **Privacy Focused:** No data is sent to third-party paid APIs; everything runs in your temporary Colab session.

## 🛠️ Prerequisites
* A Google Account (to access Google Colab).
* An audio file (`.mp3`, `.wav`, `.m4a`, etc.).

## 📖 How to Use

### Step 1: Open in Google Colab
1.  Go to [Google Colab](https://colab.research.google.com/).
2.  Create a **New Notebook**.
3.  **Important:** Go to `Runtime` > `Change runtime type` > Select **T4 GPU**.

### Step 2: Paste the Code
Copy the two blocks of code provided in the script into two separate cells in your notebook.

### Step 3: Run the Tool
1.  Run the **Initialize Tool** cell first. Wait for it to say "Tool Initialized Successfully".
2.  Run the **Upload & Generate** cell.
3.  Click the **"Choose Files"** button that appears.
4.  Select your audio file.

### Step 4: Download
Once processing is complete, the tool will automatically download a `.srt` file to your computer.

## ⚙️ Configuration (Optional)
You can change the model size in the code to balance speed vs. accuracy:

```python
model = whisper.load_model("medium")
```
