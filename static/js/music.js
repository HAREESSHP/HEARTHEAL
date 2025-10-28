// Telugu Music Player functionality
let currentEmotion = 'all';
let allSongs = [];
let currentPlaylist = [];
let currentSongIndex = 0;
let player;
let isPlaying = false;
let pageLoaded = false;

// Load songs on page load
document.addEventListener('DOMContentLoaded', () => {
    if (pageLoaded) return; // Prevent multiple loads
    pageLoaded = true;
    
    // Check if we have a token
    if (!HeartHeal.getToken()) {
        window.location.href = '/login';
        return;
    }
    
    loadSongs();
});

// YouTube IFrame API ready
function onYouTubeIframeAPIReady() {
    console.log('YouTube API Ready');
}

// Load songs
async function loadSongs() {
    const grid = document.getElementById('songsGrid');
    grid.innerHTML = '<div class="spinner"></div>';
    
    try {
        const data = await HeartHeal.apiRequest('/music/all');
        allSongs = data.songs;
        currentPlaylist = allSongs;
        
        if (!allSongs || allSongs.length === 0) {
            grid.innerHTML = `
                <div class="empty-state" style="grid-column: 1 / -1;">
                    <div class="empty-state-icon">🎵</div>
                    <h3>No songs available yet</h3>
                    <p>Songs will be loaded automatically</p>
                </div>
            `;
            return;
        }
        
        displaySongs(allSongs);
    } catch (error) {
        console.error('Error loading songs:', error);
        
        // Don't show error if it's unauthorized (already redirecting)
        if (error.message === 'Unauthorized') {
            return;
        }
        
        grid.innerHTML = `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <div class="empty-state-icon">🎵</div>
                <h3>Unable to load songs</h3>
                <p>${error.message || 'Please try again later'}</p>
                <button class="btn btn-primary" onclick="loadSongs()" style="margin-top: 20px;">
                    🔄 Retry
                </button>
            </div>
        `;
    }
}

// Filter by emotion
async function filterByEmotion(emotion) {
    currentEmotion = emotion;
    
    // Update active button
    document.querySelectorAll('.emotion-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.getAttribute('data-emotion') === emotion) {
            btn.classList.add('active');
        }
    });
    
    // Update section title
    const titles = {
        'all': 'Telugu Hit Songs',
        'happy': 'Happy Telugu Songs',
        'sad': 'Emotional Telugu Songs',
        'hopeful': 'Hopeful Telugu Songs',
        'neutral': 'Calm Telugu Songs'
    };
    document.getElementById('sectionTitle').textContent = titles[emotion] || 'Telugu Songs';
    
    if (emotion === 'all') {
        currentPlaylist = allSongs;
        displaySongs(allSongs);
    } else {
        try {
            const data = await HeartHeal.apiRequest(`/music/by-emotion/${emotion}`);
            currentPlaylist = data.songs;
            displaySongs(data.songs);
        } catch (error) {
            HeartHeal.showError('Failed to load songs for this emotion');
        }
    }
}

// Search songs - Now searches YouTube directly!
async function searchSongs() {
    const query = document.getElementById('searchInput').value.trim();
    
    if (!query) {
        loadSongs();
        return;
    }
    
    const grid = document.getElementById('songsGrid');
    grid.innerHTML = '<div class="spinner"></div>';
    
    try {
        // First try our database
        const data = await HeartHeal.apiRequest(`/music/search?q=${encodeURIComponent(query)}`);
        
        if (data.songs && data.songs.length > 0) {
            currentPlaylist = data.songs;
            displaySongs(data.songs);
            document.getElementById('sectionTitle').textContent = `Results for "${query}"`;
        } else {
            // If no results in database, search YouTube directly
            searchYouTube(query);
        }
    } catch (error) {
        // If API fails, search YouTube directly
        searchYouTube(query);
    }
}

// Search YouTube directly
function searchYouTube(query) {
    const grid = document.getElementById('songsGrid');
    
    // Create YouTube search results
    const youtubeSearchUrl = `https://www.youtube.com/results?search_query=${encodeURIComponent(query + ' telugu song')}`;
    
    // Generate YouTube search results using iframe
    grid.innerHTML = `
        <div style="grid-column: 1 / -1; text-align: center; padding: 40px;">
            <h3 style="color: #FF69B4; margin-bottom: 20px;">🔍 Searching YouTube for "${query}"</h3>
            <p style="color: #666; margin-bottom: 30px;">Here are some ways to find your song:</p>
            
            <div style="display: grid; gap: 20px; max-width: 800px; margin: 0 auto;">
                <div style="background: white; padding: 30px; border-radius: 15px; box-shadow: 0 5px 20px rgba(0,0,0,0.1);">
                    <h4 style="color: #333; margin-bottom: 15px;">🎵 Search on YouTube</h4>
                    <p style="color: #666; margin-bottom: 20px;">Click below to search YouTube directly:</p>
                    <a href="${youtubeSearchUrl}" target="_blank" class="btn btn-primary" style="display: inline-block; text-decoration: none;">
                        Open YouTube Search
                    </a>
                </div>
                
                <div style="background: white; padding: 30px; border-radius: 15px; box-shadow: 0 5px 20px rgba(0,0,0,0.1);">
                    <h4 style="color: #333; margin-bottom: 15px;">📺 Or Paste YouTube URL</h4>
                    <p style="color: #666; margin-bottom: 15px;">Found a song? Paste the YouTube URL here:</p>
                    <div style="display: flex; gap: 10px;">
                        <input 
                            type="text" 
                            id="youtubeUrl" 
                            placeholder="https://www.youtube.com/watch?v=..." 
                            style="flex: 1; padding: 12px; border: 2px solid #e0e0e0; border-radius: 8px; font-size: 14px;"
                        />
                        <button onclick="playYouTubeUrl()" class="btn btn-primary">
                            ▶️ Play
                        </button>
                    </div>
                </div>
                
                <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                    <p style="color: #666; font-size: 0.9rem; margin: 0;">
                        💡 Tip: Search for Telugu songs by title, artist, or movie name on YouTube, then paste the URL here to play!
                    </p>
                </div>
            </div>
            
            <button onclick="loadSongs()" class="btn btn-outline" style="margin-top: 30px;">
                ← Back to Library
            </button>
        </div>
    `;
    
    document.getElementById('sectionTitle').textContent = `YouTube Search: "${query}"`;
}

// Play YouTube URL directly
function playYouTubeUrl() {
    const urlInput = document.getElementById('youtubeUrl');
    const url = urlInput.value.trim();
    
    if (!url) {
        alert('Please enter a YouTube URL');
        return;
    }
    
    // Extract video ID from URL
    let videoId = null;
    
    // Handle different YouTube URL formats
    if (url.includes('youtube.com/watch?v=')) {
        videoId = url.split('v=')[1]?.split('&')[0];
    } else if (url.includes('youtu.be/')) {
        videoId = url.split('youtu.be/')[1]?.split('?')[0];
    } else if (url.includes('youtube.com/embed/')) {
        videoId = url.split('embed/')[1]?.split('?')[0];
    }
    
    if (!videoId) {
        alert('Invalid YouTube URL. Please use a valid YouTube link.');
        return;
    }
    
    // Create a temporary song object
    const customSong = {
        id: 'custom_' + Date.now(),
        title: 'Custom Song',
        artist: 'YouTube',
        movie: 'Custom',
        youtube_id: videoId,
        emotion: 'happy',
        tags: ['custom']
    };
    
    // Add to playlist and play
    currentPlaylist = [customSong];
    currentSongIndex = 0;
    playSong(0);
    
    // Clear input
    urlInput.value = '';
    
    HeartHeal.showSuccess('Playing your song! 🎵');
}

// Handle search key press
function handleSearchKeyPress(event) {
    if (event.key === 'Enter') {
        searchSongs();
    }
}

// Display songs
function displaySongs(songs) {
    const grid = document.getElementById('songsGrid');
    
    if (songs.length === 0) {
        grid.innerHTML = `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <div class="empty-state-icon">🎵</div>
                <h3>No songs found</h3>
                <p>Try adjusting your filters or search terms</p>
            </div>
        `;
        return;
    }
    
    grid.innerHTML = songs.map((song, index) => {
        // Generate color based on emotion
        const emotionColors = {
            'happy': 'linear-gradient(135deg, #FFD700, #FF6347)',
            'sad': 'linear-gradient(135deg, #4682B4, #1e3a8a)',
            'hopeful': 'linear-gradient(135deg, #90EE90, #32CD32)',
            'neutral': 'linear-gradient(135deg, #DDA0DD, #9370DB)'
        };
        const bgColor = emotionColors[song.emotion] || 'linear-gradient(135deg, #FFB6C1, #FF69B4)';
        
        return `
        <div class="song-card">
            <div class="song-thumbnail" style="background: ${bgColor}; display: flex; align-items: center; justify-content: center; flex-direction: column;">
                <div style="font-size: 4rem; margin-bottom: 10px;">🎵</div>
                <div style="color: white; font-weight: 600; text-align: center; padding: 0 10px; text-shadow: 0 2px 4px rgba(0,0,0,0.3);">${song.title}</div>
            </div>
            <div class="song-info">
                <div class="song-title">${song.title}</div>
                <div class="song-artist">🎤 ${song.artist}</div>
                <div class="song-movie">🎬 ${song.movie}</div>
                <div class="song-tags">
                    ${song.tags.slice(0, 3).map(tag => `<span class="song-tag">${tag}</span>`).join('')}
                </div>
                <button class="play-btn" onclick="playSong(${index})">
                    ▶️ Play Now
                </button>
            </div>
        </div>
    `;
    }).join('');
}

// Play song
function playSong(index) {
    currentSongIndex = index;
    const song = currentPlaylist[index];
    
    if (!song) return;
    
    // Show now playing
    document.getElementById('nowPlaying').style.display = 'block';
    document.getElementById('currentTitle').textContent = song.title;
    document.getElementById('currentArtist').textContent = `🎤 ${song.artist}`;
    document.getElementById('currentMovie').textContent = `🎬 ${song.movie}`;
    
    // Load video
    const playerDiv = document.getElementById('videoPlayer');
    playerDiv.innerHTML = `
        <iframe 
            id="youtubePlayer"
            src="https://www.youtube.com/embed/${song.youtube_id}?autoplay=1&enablejsapi=1" 
            frameborder="0" 
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
            allowfullscreen>
        </iframe>
    `;
    
    isPlaying = true;
    document.getElementById('playPauseBtn').textContent = '⏸️';
    
    // Add to listening history
    addToHistory(song.id);
    
    // Scroll to player
    playerDiv.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

// Toggle play/pause
function togglePlayPause() {
    // Note: YouTube iframe API would be needed for full control
    // For now, this is a placeholder
    isPlaying = !isPlaying;
    document.getElementById('playPauseBtn').textContent = isPlaying ? '⏸️' : '▶️';
}

// Previous song
function previousSong() {
    if (currentSongIndex > 0) {
        playSong(currentSongIndex - 1);
    } else {
        playSong(currentPlaylist.length - 1); // Loop to last
    }
}

// Next song
function nextSong() {
    if (currentSongIndex < currentPlaylist.length - 1) {
        playSong(currentSongIndex + 1);
    } else {
        playSong(0); // Loop to first
    }
}

// Add to listening history
async function addToHistory(songId) {
    try {
        await HeartHeal.apiRequest('/music/history', {
            method: 'POST',
            body: JSON.stringify({
                song_id: songId
            })
        });
    } catch (error) {
        console.error('Failed to add to history:', error);
    }
}

// Get personalized recommendations
async function getPersonalizedRecommendations() {
    try {
        const emotion = 'happy'; // You can get this from user's latest mood
        
        const data = await HeartHeal.apiRequest(`/music/recommendations?emotion=${emotion}`);
        currentPlaylist = data.songs;
        displaySongs(data.songs);
        document.getElementById('sectionTitle').textContent = 'Recommended for You';
    } catch (error) {
        console.error('Failed to load recommendations:', error);
        loadSongs();
    }
}

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    if (e.code === 'Space' && e.target.tagName !== 'INPUT') {
        e.preventDefault();
        togglePlayPause();
    } else if (e.code === 'ArrowLeft') {
        previousSong();
    } else if (e.code === 'ArrowRight') {
        nextSong();
    }
});
