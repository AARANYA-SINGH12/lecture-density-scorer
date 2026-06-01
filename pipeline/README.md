# 🎬 Lecture Density Scorer

> Paste any YouTube lecture link. Find out exactly which minutes are worth watching — and skip the rest.

---

## 🎯 The Problem

A typical 1-hour lecture has maybe 20 minutes of genuinely dense content. The rest is repetition, filler words, administrative talk, and slow-paced examples. But you have no way of knowing *which* 20 minutes — so you watch the whole thing.

Lecture Density Scorer fixes that.

---

## ⚡ How It Works

```
YouTube URL
    ↓
yt-dlp downloads audio only
    ↓
OpenAI Whisper transcribes it locally (no API key needed)
    ↓
Transcript split into 5-minute chunks
    ↓
Each chunk scored across 4 NLP dimensions
    ↓
🟢 Watch  🟡 Skim  🔴 Skip
```

---

## 📊 The 4 Scoring Dimensions

| Dimension | What it measures |
|---|---|
| **Concept Density** | Unique technical words per minute |
| **Repetition Rate** | How much content repeats from earlier chunks |
| **Filler Score** | Frequency of "um", "basically", "you know" etc. |
| **Information Gain** | New vocabulary introduced vs. everything seen before |

All 4 scores are combined into a final **0–10 density score** per chunk.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| Flask | Web framework |
| yt-dlp | YouTube audio extraction |
| OpenAI Whisper | Local speech-to-text transcription |
| NLTK | NLP tokenization and stopword filtering |
| Plotly | Data visualization |

**100% free. No API keys. No subscriptions. Runs entirely on your machine.**

---

## 🚀 Run It Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/lecture-density-scorer.git
cd lecture-density-scorer
```

### 2. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 3. Install ffmpeg (required for audio processing)

**Mac:**
```bash
brew install ffmpeg
```
**Linux:**
```bash
sudo apt install ffmpeg
```
**Windows:** Download from [ffmpeg.org](https://ffmpeg.org) and add to PATH

### 4. Download NLTK data
```bash
python3 -c "import nltk; nltk.download('stopwords'); nltk.download('punkt_tab')"
```

### 5. Run the app
```bash
python3 app.py
```

### 6. Open in browser
```
http://127.0.0.1:5000
```

---

## 📁 Project Structure

```
lecture-density-scorer/
├── pipeline/
│   ├── downloader.py      # yt-dlp audio extraction
│   ├── transcriber.py     # Whisper transcription
│   ├── chunker.py         # 5-minute window chunking
│   └── scorer.py          # 4 NLP scoring functions
├── templates/
│   ├── index.html         # URL input page
│   └── results.html       # Heatmap dashboard
├── temp/                  # Temporary audio storage
├── app.py                 # Flask routes
└── requirements.txt
```

---

## 📸 Screenshot

![Results Page](assets/screenshot.png)

---

## 💡 Example Output

For a 55-minute LangChain lecture:

```
Total duration:   55 minutes
Worth watching:   10 minutes
Time saved:       45 minutes

🟢 00:00 → 05:00   Score: 9.21  (Introduction + core concepts)
🟢 05:00 → 10:00   Score: 7.37  (Output parser implementation)
🟡 10:00 → 15:00   Score: 5.12  (Slow-paced example walkthrough)
🔴 15:00 → 20:00   Score: 3.84  (Recap of previous video)
```

---

## 🧠 Built By

**Aaranya Singh** — 2nd Year Engineering Student

---