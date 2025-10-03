import yt_dlp
import os
import time
from typing import Optional

# Configure download settings
DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'downloads')
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_audio(url: str, max_retries=3) -> Optional[str]:
    """Download audio from a YouTube video URL."""
    for attempt in range(max_retries):
        try:
            # Configure yt-dlp options without requiring FFmpeg
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
                'quiet': False,
                'no_warnings': False,
                # Restrict filenames to avoid issues
                'restrictfilenames': True
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                print(f"Successfully downloaded: {info.get('title')}")
                return info.get('title')
                
        except Exception as e:
            print(f"Attempt {attempt + 1}/{max_retries} failed: {str(e)}")
            if attempt < max_retries - 1:
                wait_time = (attempt + 1) * 5
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                print(f"Failed to download after {max_retries} attempts")
                return None

def process_playlist(playlist_url: str):
    """Process all videos in a playlist."""
    ydl_opts = {
        'quiet': True,
        'extract_flat': 'in_playlist',
        'no_warnings': False,
        'ignoreerrors': True
    }
    
    try:
        print(f"Fetching playlist: {playlist_url}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            playlist_info = ydl.extract_info(playlist_url, download=False)
            
            # Debug information
            print(f"Playlist info keys: {playlist_info.keys() if playlist_info else 'None'}")
            
            if not playlist_info or 'entries' not in playlist_info:
                print("No videos found in playlist or invalid playlist URL")
                # Try to download as a single video if it's not a playlist
                print("Attempting to download as a single video...")
                download_audio(playlist_url)
                return

            videos = playlist_info['entries']
            # Filter out None entries (private or deleted videos)
            videos = [v for v in videos if v]
            print(f"Found {len(videos)} videos in playlist")

            for index, video in enumerate(videos, 1):
                if 'id' not in video:
                    print(f"\nSkipping video {index} - missing ID")
                    continue
                    
                video_url = f"https://www.youtube.com/watch?v={video['id']}"
                print(f"\nProcessing video {index}/{len(videos)}")
                print(f"URL: {video_url}")
                
                if title := download_audio(video_url):
                    print(f"Successfully downloaded: {title}")
                else:
                    print(f"Failed to download video {index}")
                
                time.sleep(2)  # Small delay between downloads

    except Exception as e:
        print(f"Error processing playlist: {str(e)}")

def main():
    playlist_url = 'https://www.youtube.com/watch?v=3agC6do-624&list=PLNHjppuec0D2U4claMq9wm-RmPKxKWk4F'
    print("Starting playlist download...")
    process_playlist(playlist_url)
    print("\nDownload process completed")

if __name__ == "__main__":
    main()