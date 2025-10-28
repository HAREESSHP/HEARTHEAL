// Journal functionality
let pageLoaded = false;

document.addEventListener('DOMContentLoaded', () => {
    if (pageLoaded) return;
    pageLoaded = true;
    
    if (!HeartHeal.getToken()) {
        window.location.href = '/login';
        return;
    }
    
    loadJournalEntries();
    loadStats();
    
    // Form submission
    document.getElementById('journalForm').addEventListener('submit', handleSubmit);
});

// Load journal entries
async function loadJournalEntries() {
    const container = document.getElementById('journalEntries');
    container.innerHTML = '<div class="spinner"></div>';
    
    try {
        const data = await HeartHeal.apiRequest('/journal/entries');
        displayEntries(data.entries || []);
    } catch (error) {
        console.error('Error loading entries:', error);
        container.innerHTML = `
            <div style="text-align: center; padding: 60px 20px; color: #666;">
                <div style="font-size: 4rem; margin-bottom: 20px;">📝</div>
                <h3>No entries yet</h3>
                <p>Start journaling today to track your emotional journey!</p>
            </div>
        `;
    }
}

// Display entries
function displayEntries(entries) {
    const container = document.getElementById('journalEntries');
    
    if (entries.length === 0) {
        container.innerHTML = `
            <div style="text-align: center; padding: 60px 20px; color: #666;">
                <div style="font-size: 4rem; margin-bottom: 20px;">📝</div>
                <h3>No entries yet</h3>
                <p>Start journaling today to track your emotional journey!</p>
            </div>
        `;
        return;
    }
    
    container.innerHTML = entries.map(entry => {
        const date = new Date(entry.created_at);
        const moodClass = `mood-${entry.mood}`;
        const sentimentClass = entry.sentiment > 0 ? 'sentiment-positive' : 
                              entry.sentiment < 0 ? 'sentiment-negative' : 
                              'sentiment-neutral';
        const sentimentLabel = entry.sentiment > 0 ? '😊 Positive' : 
                              entry.sentiment < 0 ? '😔 Negative' : 
                              '😐 Neutral';
        
        return `
            <div class="journal-entry">
                <div class="entry-header">
                    <div class="entry-date">
                        📅 ${date.toLocaleDateString('en-US', { 
                            weekday: 'long', 
                            year: 'numeric', 
                            month: 'long', 
                            day: 'numeric' 
                        })}
                    </div>
                    <div class="entry-mood ${moodClass}">
                        ${getMoodEmoji(entry.mood)} ${entry.mood}
                    </div>
                </div>
                <div class="entry-content">${entry.content}</div>
                <div>
                    <span class="entry-sentiment ${sentimentClass}">
                        ${sentimentLabel}
                    </span>
                </div>
            </div>
        `;
    }).join('');
}

// Get mood emoji
function getMoodEmoji(mood) {
    const emojis = {
        'happy': '😊',
        'sad': '😢',
        'anxious': '😰',
        'angry': '😠',
        'neutral': '😐'
    };
    return emojis[mood] || '😐';
}

// Load stats
async function loadStats() {
    try {
        const data = await HeartHeal.apiRequest('/journal/stats');
        
        document.getElementById('totalEntries').textContent = data.total_entries || 0;
        document.getElementById('currentStreak').textContent = data.current_streak || 0;
        document.getElementById('positiveCount').textContent = data.positive_count || 0;
        document.getElementById('avgSentiment').textContent = 
            data.avg_sentiment ? `${Math.round(data.avg_sentiment * 100)}%` : '0%';
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// Handle form submission
async function handleSubmit(e) {
    e.preventDefault();
    
    const mood = document.getElementById('mood').value;
    const content = document.getElementById('content').value;
    
    if (!mood || !content) {
        HeartHeal.showError('Please fill in all fields');
        return;
    }
    
    try {
        await HeartHeal.apiRequest('/journal/entries', {
            method: 'POST',
            body: JSON.stringify({ mood, content })
        });
        
        HeartHeal.showSuccess('Journal entry saved! 📝');
        
        // Reset form
        document.getElementById('journalForm').reset();
        
        // Reload entries and stats
        loadJournalEntries();
        loadStats();
    } catch (error) {
        HeartHeal.showError('Failed to save entry: ' + error.message);
    }
}
