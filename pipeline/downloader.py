import os
import yt_dlp

def download_audio(url):
    os.makedirs("temp", exist_ok=True)

    options = {
        "format" : "bestaudio/best",
        "postprocessors" : [
            {
                "key" : "FFmpegExtractAudio",
                "preferredcodec" : "mp3",
                "preferredquality" : "192",
            }
        ],
        "outtmpl" : "temp/audio.%(ext)s",
        "quiet" : True
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])

    return "temp/audio.mp3"

def get_video_title(url):
    try:
        options = {
            "quiet": True,
            "skip_download": True
            }
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)
        return info["title"]
    except:
        return "Lecture Analysis"

if __name__ == "__main__":
    path = download_audio("https://www.youtube.com/watch?v=ZK3O402wf1c")
    print("Saved to:", path)