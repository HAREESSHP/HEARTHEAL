// Achievements functionality
let pageLoaded = false;

document.addEventListener('DOMContentLoaded', () => {
    if (pageLoaded) return;
    pageLoaded = true;
    
    if (!HeartHeal.getToken()) {
        window.location.href = '/login';
        return;
    }
    
    loadAchievements();
});

// Load achievements
async function loadAchievements() {
    const grid = document.getElementById('achievementsGrid');
    grid.innerHTML = '<div class="spinner"></div>';
    
    try {
        const data = await HeartHeal.apiRequest('/achievements');
        displayAchievements(data.achievements || []);
        updateProgress(data.achievements || []);
    } catch (error) {
        console.error('Error loading achievements:', error);
        grid.innerHTML = `
            <div style="grid-column: 1 / -1; text-align: center; padding: 60px 20px; color: #666;">
                <div style="font-size: 4rem; margin-bottom: 20px;">🏆</div>
                <h3>Unable to load achievements</h3>
                <p>Please try again later</p>
            </div>
        `;
    }
}

// Display achievements
function displayAchievements(achievements) {
    const grid = document.getElementById('achievementsGrid');
    
    if (achievements.length === 0) {
        grid.innerHTML = `
            <div style="grid-column: 1 / -1; text-align: center; padding: 60px 20px; color: #666;">
                <div style="font-size: 4rem; margin-bottom: 20px;">🏆</div>
                <h3>No achievements yet</h3>
                <p>Start your journey to unlock badges!</p>
            </div>
        `;
        return;
    }
    
    grid.innerHTML = achievements.map(achievement => {
        const isUnlocked = achievement.unlocked;
        const progress = achievement.progress || 0;
        const requirement = achievement.requirement || 100;
        const progressPercent = Math.min((progress / requirement) * 100, 100);
        
        return `
            <div class="achievement-card ${isUnlocked ? 'unlocked' : 'locked'}">
                ${isUnlocked ? '<div class="unlock-badge">✓</div>' : ''}
                <div class="achievement-icon">${achievement.icon}</div>
                <div class="achievement-title">${achievement.name}</div>
                <div class="achievement-desc">${achievement.description}</div>
                
                ${!isUnlocked ? `
                    <div class="achievement-progress">
                        <div class="achievement-progress-bar" style="width: ${progressPercent}%"></div>
                    </div>
                    <div style="font-size: 0.85rem; color: #666; margin-bottom: 10px;">
                        ${progress} / ${requirement}
                    </div>
                ` : ''}
                
                <div class="achievement-status ${isUnlocked ? 'status-unlocked' : 'status-locked'}">
                    ${isUnlocked ? '✓ Unlocked' : '🔒 Locked'}
                </div>
                
                ${isUnlocked && achievement.unlocked_at ? `
                    <div style="font-size: 0.8rem; color: #999; margin-top: 10px;">
                        Unlocked: ${new Date(achievement.unlocked_at).toLocaleDateString()}
                    </div>
                ` : ''}
            </div>
        `;
    }).join('');
}

// Update progress
function updateProgress(achievements) {
    const total = achievements.length;
    const unlocked = achievements.filter(a => a.unlocked).length;
    const percent = total > 0 ? Math.round((unlocked / total) * 100) : 0;
    
    // Update progress circle
    document.getElementById('progressPercent').textContent = `${percent}%`;
    document.getElementById('unlockedCount').textContent = unlocked;
    document.getElementById('totalCount').textContent = total;
    
    // Update circle gradient
    const circle = document.getElementById('progressCircle');
    const degrees = (percent / 100) * 360;
    circle.style.background = `conic-gradient(#eab308 ${degrees}deg, #f3f4f6 ${degrees}deg)`;
    
    // Calculate total points
    const totalPoints = achievements
        .filter(a => a.unlocked)
        .reduce((sum, a) => sum + (a.points || 10), 0);
    
    document.getElementById('totalPoints').textContent = totalPoints;
    
    // Determine rank
    let rank = 'Beginner';
    if (totalPoints >= 100) rank = 'Expert';
    else if (totalPoints >= 50) rank = 'Advanced';
    else if (totalPoints >= 20) rank = 'Intermediate';
    
    document.getElementById('currentRank').textContent = rank;
    
    // Recent unlocks (this week)
    const oneWeekAgo = new Date();
    oneWeekAgo.setDate(oneWeekAgo.getDate() - 7);
    
    const recentUnlocks = achievements.filter(a => 
        a.unlocked && a.unlocked_at && new Date(a.unlocked_at) > oneWeekAgo
    ).length;
    
    document.getElementById('recentUnlocks').textContent = recentUnlocks;
}
