from flask import Flask, render_template, request, redirect, url_for
import os
from pipeline.downloader import download_audio, get_video_title
from pipeline.transcriber import transcribe
from pipeline.chunker import chunk_segments
from pipeline.scorer import (
    concept_density,
    repetition_rate,
    filler_score,
    information_gain,
    combine_scores,
    classify_chunk
)

def format_time(seconds):
    minutes = int(seconds) // 60
    secs    = int(seconds) % 60
    return f"{minutes:02d}:{secs:02d}"

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMP_DIR = os.path.join(BASE_DIR, "temp")
os.makedirs(TEMP_DIR, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    url = request.form["url"]  
    if "youtube.com" not in url and "youtu.be" not in url:
            return render_template("index.html", error="Please enter a valid YouTube URL")
    
    title = get_video_title(url)

    if os.path.exists(os.path.join(TEMP_DIR, "audio.mp3")):
        os.remove(os.path.join(TEMP_DIR, "audio.mp3"))
    
    try:
        #run the pipeline
        audio_path = os.path.join(TEMP_DIR, "audio.mp3")
        download_audio(url, audio_path)
        segments = transcribe(os.path.join(TEMP_DIR, "audio.mp3"))
        chunks = chunk_segments(segments)

        # score every chunk
        results = []
        watch_chunks = 0 
        for i, chunk in enumerate(chunks):
            duration = (chunk["end"] - chunk["start"]) / 60
            prev = chunks[:i]

            cd    = concept_density(chunk["text"], duration)
            rr    = repetition_rate(chunk["text"], prev)
            fs    = filler_score(chunk["text"])
            ig    = information_gain(chunk["text"], prev)
            final = combine_scores(cd, rr, fs, ig)
            rating = classify_chunk(final)

            if rating == "watch":
                watch_chunks += 1

            results.append({
                "chunk_number": i + 1,
                "start":  format_time(chunk["start"]),
                "end":    format_time(chunk["end"]),
                "score":  round(final, 2),
                "rating": rating,
                "text":   chunk["text"][:150]   
            })

        total_chunks = len(results)
        watch_minutes = watch_chunks * 5
        total_minutes = total_chunks * 5

        return render_template("results.html",
                                results=results,
                                total_minutes=total_minutes,
                                watch_minutes=watch_minutes,
                                title = title)

    except Exception as e:
        if os.path.exists(os.path.join(TEMP_DIR, "audio.mp3")):
            os.remove(os.path.join(TEMP_DIR, "audio.mp3"))
        return render_template("index.html", error="Something went wrong. Please try another URL.")



if __name__ == "__main__":
    app.run(debug=True)