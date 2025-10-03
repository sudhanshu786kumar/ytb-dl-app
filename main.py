from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import asyncio
import os
import uvicorn
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware

# Import the YouTube downloader functionality
import songs

# Ensure downloads directory exists
downloads_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")
os.makedirs(downloads_dir, exist_ok=True)

app = FastAPI()

# Mount static files directory
static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# Set up templates
templates_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
templates = Jinja2Templates(directory=templates_dir)

# Models for API requests and responses
class DownloadRequest(BaseModel):
    url: str

class DownloadResponse(BaseModel):
    success: bool
    message: str
    title: Optional[str] = None
    file_path: Optional[str] = None

class PlaylistResponse(BaseModel):
    success: bool
    message: str
    videos: List[dict] = []

@app.get("/", response_class=HTMLResponse)
async def get_index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/download", response_model=DownloadResponse)
async def download_audio(download_req: DownloadRequest):
    try:
        # Use the existing download_audio function from songs.py
        title = songs.download_audio(download_req.url)
        
        if title:
            file_path = os.path.join(songs.DOWNLOAD_DIR, f"{title}")
            return DownloadResponse(
                success=True,
                message=f"Successfully downloaded: {title}",
                title=title,
                file_path=file_path
            )
        else:
            return DownloadResponse(
                success=False,
                message="Failed to download the audio"
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/playlist", response_model=PlaylistResponse)
async def process_playlist(download_req: DownloadRequest):
    try:
        # Create a custom function to process playlist and return results
        results = await process_playlist_with_progress(download_req.url)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def process_playlist_with_progress(playlist_url: str) -> PlaylistResponse:
    """Process a playlist and return structured results."""
    try:
        # Configure yt-dlp options for playlist extraction
        ydl_opts = {
            'quiet': True,
            'extract_flat': 'in_playlist',
            'no_warnings': False,
            'ignoreerrors': True
        }
        
        # Extract playlist information
        with songs.yt_dlp.YoutubeDL(ydl_opts) as ydl:
            playlist_info = ydl.extract_info(playlist_url, download=False)
            
            if not playlist_info or 'entries' not in playlist_info:
                # Try as a single video
                title = songs.download_audio(playlist_url)
                if title:
                    return PlaylistResponse(
                        success=True,
                        message="Downloaded single video",
                        videos=[{"title": title, "status": "downloaded"}]
                    )
                else:
                    return PlaylistResponse(
                        success=False,
                        message="Invalid URL or unable to extract video information"
                    )

            # Process playlist entries
            videos = [v for v in playlist_info['entries'] if v]
            results = []
            
            for video in videos:
                if 'id' not in video:
                    continue
                    
                video_url = f"https://www.youtube.com/watch?v={video['id']}"
                title = video.get('title', f"Video {video['id']}")
                
                # Download each video
                downloaded_title = songs.download_audio(video_url)
                
                results.append({
                    "id": video['id'],
                    "title": title,
                    "status": "downloaded" if downloaded_title else "failed"
                })
                
                # Small delay between downloads
                await asyncio.sleep(1)
            
            return PlaylistResponse(
                success=True,
                message=f"Processed {len(results)} videos",
                videos=results
            )
                
    except Exception as e:
        return PlaylistResponse(
            success=False,
            message=f"Error processing playlist: {str(e)}"
        )


if __name__ == "__main__":
    # Get port from environment variable for deployment platforms
    port = int(os.environ.get("PORT", 8000))
    # Add this after creating the app instance
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Allows all origins
        allow_credentials=True,
        allow_methods=["*"],  # Allows all methods
        allow_headers=["*"],  # Allows all headers
    )
    uvicorn.run("main:app", host="0.0.0.0", port=port)