# main.py

from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse, JSONResponse
from yt_dlp import YoutubeDL
import requests
import io

app = FastAPI(title="Video Downloader API")

@app.get("/")
def home():
    return {"message": "Welcome to Video Downloader API 🎥"}

@app.get("/info")
def get_video_info(url: str = Query(..., description="Enter video URL")):
    """
    Get video details (title, thumbnail, formats etc.)
    """
    try:
        ydl_opts = {"quiet": True, "format": "best"}
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

        return {
            "title": info["title"],
            "thumbnail": info.get("thumbnail"),
            "duration": info.get("duration"),
            "ext": info.get("ext"),
            "url": url
        }

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=400)


@app.get("/download")
def download_video(url: str = Query(..., description="Enter video URL")):
    """
    Stream video file for download
    """
    try:
        ydl_opts = {"format": "best", "quiet": True}
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            video_url = info["url"]

        # Stream video in chunks
        response = requests.get(video_url, stream=True)
        if response.status_code != 200:
            return JSONResponse(content={"error": "Unable to fetch video"}, status_code=400)

        return StreamingResponse(
            response.iter_content(chunk_size=1024 * 256),
            media_type="video/mp4",
            headers={"Content-Disposition": f"attachment; filename={info['title']}.mp4"}
        )

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=400)
