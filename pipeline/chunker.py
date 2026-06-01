from pipeline.transcriber import transcribe
from pipeline.downloader import download_audio

def chunk_segments(segments, window_minutes=5):
    window_seconds = window_minutes * 60

    chunks = []       # to collect finished chunks

    current_text  = ""                  # text accumulating in current window
    current_start = 0                   # start time of current window
    current_end   = window_seconds      # end time of current window

    for segment in segments:
        if segment["start"] < current_end:          # if segment is in current window
            current_text += " " + segment["text"]
        else:
            chunks.append({
                    "start": current_start,
                    "end":   current_end,
                    "text":  current_text.strip()
                })
           
            current_start = current_end
            current_end   = current_end + window_seconds
            current_text  = segment["text"]
    
    chunks.append({
        "start": current_start,
        "end":   current_end,
        "text":  current_text.strip()
        })
    
    return chunks

if __name__ == "__main__":
    download_audio("https://www.youtube.com/watch?v=ZK3O402wf1c")
    segments = transcribe("temp/audio.mp3")
    chunks = chunk_segments(segments)

    print(f"Total chunks: {len(chunks)}")
    for chunk in chunks:
        print(f"\n[{chunk['start']}s → {chunk['end']}s]")
        print(chunk['text'][:100])