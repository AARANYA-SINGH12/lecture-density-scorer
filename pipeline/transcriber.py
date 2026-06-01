import whisper

def transcribe(audio_path):
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)

    segments = []                    

    for segment in result["segments"]:
        clean = {
            "start": segment["start"],
            "end":   segment["end"],
            "text":  segment["text"].strip()
        } 
        segments.append(clean)       

    return segments

if __name__ == "__main__":
    segments = transcribe("temp/audio.mp3")
    for seg in segments[:10]:
        print(seg)