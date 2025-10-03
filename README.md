# YouTube Music Downloader

A web application built with FastAPI that allows users to download audio from YouTube videos and playlists.

## Features

- Download audio from single YouTube videos
- Download audio from entire YouTube playlists
- Modern, responsive UI
- Real-time status updates
- Error handling and retry logic

## Local Development

### Prerequisites

- Python 3.9+
- pip

### Setup

1. Clone the repository
2. Create a virtual environment: `python -m venv .venv`
3. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Linux/Mac: `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run the application: `uvicorn main:app --reload`
6. Open your browser and navigate to `http://127.0.0.1:8000`

## Deployment

This application can be deployed for free using several platforms. Here are instructions for the recommended options:

### Option 1: Deploy to Render (Free Tier)

1. Create a [Render](https://render.com/) account
2. Click "New Web Service"
3. Connect your GitHub repository
4. Configure the service:
   - Name: `youtube-music-downloader` (or your preferred name)
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Click "Create Web Service"

Notes for Render deployment:
- The free tier will spin down after periods of inactivity
- The first request after inactivity may take a few seconds to respond
- You can set up automatic deployments with GitHub Actions using the provided workflow file

### Option 2: Deploy to Railway (Free Tier)

1. Create a [Railway](https://railway.app/) account
2. Click "New Project" → "Deploy from GitHub repo"
3. Connect your GitHub repository
4. Railway will automatically detect the Procfile and deploy your application
5. Once deployed, go to Settings → Networking and generate a domain

Notes for Railway deployment:
- Railway offers a generous free tier with limited usage hours per month
- No cold starts like with Render

### Option 3: Deploy with Docker

This repository includes a Dockerfile for containerized deployment:

1. Build the Docker image:
   ```
   docker build -t youtube-music-downloader .
   ```

2. Run the container:
   ```
   docker run -p 8000:8000 -e PORT=8000 youtube-music-downloader
   ```

3. For cloud deployment with Docker:
   - Push your image to Docker Hub or GitHub Container Registry
   - Deploy to any platform that supports Docker containers

### Option 4: Deploy to Deta Space (Free Tier)

1. Create a [Deta Space](https://deta.space/) account
2. Install the Space CLI: `curl -fsSL https://get.deta.dev/space-cli.sh | sh`
3. Login to Space: `space login`
4. Initialize your project: `space new`
5. Deploy your app: `space push`

Notes for Deta Space:
- Completely free with no usage limits
- Supports Python 3.9
- No cold starts

## Limitations of Free Deployment

- Limited compute resources
- Usage restrictions (hours per month)
- Services may sleep after inactivity
- Limited storage for downloaded files

## License

MIT