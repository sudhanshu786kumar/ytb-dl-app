document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const youtubeUrlInput = document.getElementById('youtube-url');
    const downloadBtn = document.getElementById('download-btn');
    const clearBtn = document.getElementById('clear-btn');
    const statusMessage = document.getElementById('status-message');
    const progressContainer = document.getElementById('progress-container');
    const progressFill = document.getElementById('progress-fill');
    const progressText = document.getElementById('progress-text');
    const resultsContainer = document.getElementById('results-container');
    const resultsList = document.getElementById('results-list');

    // Event Listeners
    downloadBtn.addEventListener('click', handleDownload);
    clearBtn.addEventListener('click', clearForm);

    // Functions
    async function handleDownload() {
        const url = youtubeUrlInput.value.trim();
        
        if (!url) {
            showStatus('Please enter a valid YouTube URL', 'error');
            return;
        }

        if (!isValidYouTubeUrl(url)) {
            showStatus('Invalid YouTube URL format', 'error');
            return;
        }

        // Clear previous results
        resultsList.innerHTML = '';
        hideElement(resultsContainer);
        
        // Show loading state
        downloadBtn.disabled = true;
        downloadBtn.textContent = 'Processing...';
        showStatus('Processing your request...', 'info');
        showElement(progressContainer);
        
        try {
            // Determine if it's a playlist or single video
            if (url.includes('list=')) {
                await processPlaylist(url);
            } else {
                await downloadSingleVideo(url);
            }
        } catch (error) {
            showStatus(`Error: ${error.message}`, 'error');
        } finally {
            // Reset button state
            downloadBtn.disabled = false;
            downloadBtn.textContent = 'Download';
            hideElement(progressContainer);
        }
    }

    async function downloadSingleVideo(url) {
        try {
            const response = await fetch('/api/download', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ url })
            });

            const data = await response.json();
            
            if (data.success) {
                showStatus(`Successfully downloaded: ${data.title}`, 'success');
                displayResult([{
                    title: data.title,
                    status: 'downloaded'
                }]);
            } else {
                showStatus(`Failed to download: ${data.message}`, 'error');
            }
        } catch (error) {
            throw new Error(`Failed to download video: ${error.message}`);
        }
    }

    async function processPlaylist(url) {
        try {
            showStatus('Processing playlist, this may take a while...', 'info');
            
            const response = await fetch('/api/playlist', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ url })
            });

            const data = await response.json();
            
            if (data.success) {
                const successCount = data.videos.filter(v => v.status === 'downloaded').length;
                showStatus(`Downloaded ${successCount} of ${data.videos.length} videos`, 
                          successCount === data.videos.length ? 'success' : 'warning');
                displayResult(data.videos);
            } else {
                showStatus(`Failed to process playlist: ${data.message}`, 'error');
            }
        } catch (error) {
            throw new Error(`Failed to process playlist: ${error.message}`);
        }
    }

    function displayResult(videos) {
        resultsList.innerHTML = '';
        
        videos.forEach(video => {
            const item = document.createElement('div');
            item.className = `result-item ${video.status}`;
            
            const icon = document.createElement('span');
            icon.className = 'result-icon';
            icon.innerHTML = video.status === 'downloaded' ? '✅' : '❌';
            
            const title = document.createElement('span');
            title.className = 'result-title';
            title.textContent = video.title;
            
            item.appendChild(icon);
            item.appendChild(title);
            resultsList.appendChild(item);
        });
        
        showElement(resultsContainer);
    }

    function clearForm() {
        youtubeUrlInput.value = '';
        hideElement(statusMessage);
        hideElement(progressContainer);
        hideElement(resultsContainer);
        resultsList.innerHTML = '';
    }

    function showStatus(message, type = 'info') {
        statusMessage.textContent = message;
        statusMessage.className = `status-message ${type}`;
        showElement(statusMessage);
    }

    function showElement(element) {
        element.classList.remove('hidden');
    }

    function hideElement(element) {
        element.classList.add('hidden');
    }

    function isValidYouTubeUrl(url) {
        // Basic validation for YouTube URLs
        return (
            url.includes('youtube.com') || 
            url.includes('youtu.be')
        );
    }
});