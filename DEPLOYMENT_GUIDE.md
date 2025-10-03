# Deployment Guide for YouTube Music Downloader

This guide provides detailed instructions for deploying the YouTube Music Downloader application to various free hosting platforms.

## Table of Contents

1. [Preparing Your Application](#preparing-your-application)
2. [Deploying to Render](#deploying-to-render)
3. [Deploying to Railway](#deploying-to-railway)
4. [Deploying to Deta Space](#deploying-to-deta-space)
5. [Deploying with Docker](#deploying-with-docker)
6. [Setting Up GitHub Actions](#setting-up-github-actions)
7. [Troubleshooting](#troubleshooting)

## Preparing Your Application

Before deploying, ensure your application is ready:

1. Make sure all files are committed to your GitHub repository:
   ```bash
   git add .
   git commit -m "Prepare for deployment"
   git push
   ```

2. Verify your `requirements.txt` file includes all dependencies:
   - fastapi[standard]
   - pydantic
   - python-jose[cryptography]
   - passlib[bcrypt]
   - python-multipart
   - yt-dlp
   - uvicorn
   - jinja2

3. Ensure your `Procfile` contains:
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

## Deploying to Render

### Step 1: Create a Render Account

1. Go to [render.com](https://render.com/) and sign up for a free account
2. Verify your email address

### Step 2: Create a New Web Service

1. From your Render dashboard, click "New" and select "Web Service"
2. Connect your GitHub account if you haven't already
3. Select your repository

### Step 3: Configure Your Web Service

1. Fill in the following details:
   - **Name**: `youtube-music-downloader` (or your preferred name)
   - **Environment**: `Python 3`
   - **Region**: Choose the closest to your users
   - **Branch**: `main` (or your default branch)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

2. Under the "Advanced" section:
   - Set the Python version to 3.9 (or your preferred version)
   - Add any environment variables if needed

3. Click "Create Web Service"

### Step 4: Monitor Deployment

1. Render will automatically build and deploy your application
2. Monitor the logs for any errors
3. Once deployed, Render will provide you with a URL to access your application

## Deploying to Railway

### Step 1: Create a Railway Account

1. Go to [railway.app](https://railway.app/) and sign up for a free account
2. Verify your email address

### Step 2: Create a New Project

1. From your Railway dashboard, click "New Project"
2. Select "Deploy from GitHub repo"
3. Connect your GitHub account if you haven't already
4. Select your repository

### Step 3: Configure Your Project

1. Railway will automatically detect your `Procfile` and deploy your application
2. If needed, you can add environment variables in the "Variables" tab

### Step 4: Generate a Domain

1. Go to the "Settings" tab
2. Click on "Generate Domain"
3. Railway will provide you with a URL to access your application

## Deploying to Deta Space

### Step 1: Create a Deta Space Account

1. Go to [deta.space](https://deta.space/) and sign up for a free account
2. Verify your email address

### Step 2: Install the Space CLI

```bash
curl -fsSL https://get.deta.dev/space-cli.sh | sh
```

Or on Windows:

```powershell
iwr https://get.deta.dev/space-cli.ps1 -useb | iex
```

### Step 3: Login to Space

```bash
space login
```

### Step 4: Initialize Your Project

```bash
cd your-project-directory
space new
```

Follow the prompts to configure your project.

### Step 5: Deploy Your App

```bash
space push
```

Deta Space will provide you with a URL to access your application.

## Deploying with Docker

### Step 1: Build Your Docker Image

```bash
docker build -t youtube-music-downloader .
```

### Step 2: Run Your Docker Container Locally

```bash
docker run -p 8000:8000 -e PORT=8000 youtube-music-downloader
```

### Step 3: Deploy to a Cloud Provider

#### Option A: Deploy to Docker Hub

1. Tag your image:
   ```bash
   docker tag youtube-music-downloader yourusername/youtube-music-downloader
   ```

2. Push to Docker Hub:
   ```bash
   docker push yourusername/youtube-music-downloader
   ```

#### Option B: Deploy to GitHub Container Registry

1. Tag your image:
   ```bash
   docker tag youtube-music-downloader ghcr.io/yourusername/youtube-music-downloader
   ```

2. Push to GitHub Container Registry:
   ```bash
   docker push ghcr.io/yourusername/youtube-music-downloader
   ```

## Setting Up GitHub Actions

### Step 1: Create a Render Deploy Hook

1. In your Render dashboard, go to your web service
2. Click on "Settings"
3. Scroll down to "Deploy Hooks"
4. Create a new deploy hook and copy the URL

### Step 2: Add the Deploy Hook to GitHub Secrets

1. Go to your GitHub repository
2. Click on "Settings"
3. Click on "Secrets and variables" → "Actions"
4. Click "New repository secret"
5. Name: `RENDER_DEPLOY_HOOK_URL`
6. Value: Paste the deploy hook URL
7. Click "Add secret"

### Step 3: Verify the GitHub Actions Workflow

The workflow file `.github/workflows/deploy.yml` should already be set up. It will automatically trigger a deployment to Render whenever you push to the main branch.

## Troubleshooting

### Common Issues

1. **Application crashes on startup**
   - Check the logs for error messages
   - Verify all dependencies are in `requirements.txt`
   - Ensure the Python version is compatible

2. **Downloads directory issues**
   - The application creates a `downloads` directory at runtime
   - Some platforms may have restrictions on file system access
   - Consider using cloud storage for production deployments

3. **Memory or CPU limits**
   - Free tiers have limited resources
   - Optimize your application to use less memory
   - Consider upgrading to a paid tier for more resources

4. **Cold starts**
   - Free tiers often have cold starts
   - The first request may take longer to respond
   - Use a service like [UptimeRobot](https://uptimerobot.com/) to ping your application regularly

### Getting Help

If you encounter issues not covered in this guide:

1. Check the documentation for the specific deployment platform
2. Search for similar issues on Stack Overflow
3. Open an issue on the GitHub repository