// Dashboard logic
if (!HeartHeal.requireAuth()) {
    throw new Error('Not authenticated');
}

const userData = HeartHeal.getUserData();
document.getElementById('userName').textContent = userData.name;

// Load dashboard data
async function loadDashboard() {
    try {
        const data = await HeartHeal.apiRequest('/user/dashboard');
        
        // Update stats
        document.getElementById('healingProgress').textContent = data.healing_progress + '%';
        document.getElementById('moodCount').textContent = data.mood_history.length;
        
        // Update progress slider
        const slider = document.getElementById('progressSlider');
        const progressValue = document.getElementById('progressValue');
        slider.value = data.healing_progress;
        progressValue.textContent = data.healing_progress;
        
        // Load community posts
        loadCommunityPosts(data.recent_posts);
        
    } catch (error) {
        HeartHeal.showError('Failed to load dashboard');
    }
}

// Load community posts
function loadCommunityPosts(posts) {
    const container = document.getElementById('communityPosts');
    
    if (posts.length === 0) {
        container.innerHTML = '<p style="color: var(--gray-600);">No posts yet. Be the first to share!</p>';
        return;
    }
    
    container.innerHTML = posts.map(post => `
        <div style="border-bottom: 1px solid var(--gray-200); padding: 1rem 0;">
            <p style="font-weight: 600; color: var(--primary-navy); margin-bottom: 0.5rem;">
                ${post.is_anonymous ? '🔒 Anonymous' : post.author}
            </p>
            <p style="margin-bottom: 0.5rem;">${post.content}</p>
            <div style="display: flex; gap: 1rem; font-size: 0.875rem; color: var(--gray-600);">
                <span>❤️ ${post.likes}</span>
                <span>💬 ${post.comments_count}</span>
                <span>${HeartHeal.formatRelativeTime(post.created_at)}</span>
            </div>
        </div>
    `).join('');
}

// Mood form
document.getElementById('moodForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const mood = document.getElementById('mood').value;
    const activity = document.getElementById('activity').value;
    
    try {
        await HeartHeal.apiRequest('/user/mood', {
            method: 'POST',
            body: JSON.stringify({ mood, activity })
        });
        
        HeartHeal.showSuccess('Mood updated successfully!');
        document.getElementById('moodForm').reset();
        loadDashboard();
    } catch (error) {
        HeartHeal.showError('Failed to update mood');
    }
});

// Progress slider
const slider = document.getElementById('progressSlider');
const progressValue = document.getElementById('progressValue');

slider.addEventListener('input', (e) => {
    progressValue.textContent = e.target.value;
});

document.getElementById('updateProgressBtn').addEventListener('click', async () => {
    const progress = parseInt(slider.value);
    
    try {
        await HeartHeal.apiRequest('/user/healing-progress', {
            method: 'POST',
            body: JSON.stringify({ progress })
        });
        
        HeartHeal.showSuccess('Progress updated!');
        loadDashboard();
    } catch (error) {
        HeartHeal.showError('Failed to update progress');
    }
});

// Load doctors for appointment
async function loadDoctors() {
    try {
        const data = await HeartHeal.apiRequest('/doctor/list');
        const select = document.getElementById('doctorSelect');
        
        if (data.doctors.length === 0) {
            select.innerHTML = '<option value="">No doctors available</option>';
            return;
        }
        
        select.innerHTML = '<option value="">Select a doctor...</option>' +
            data.doctors.map(doctor => `
                <option value="${doctor.id}">
                    ${doctor.name} - ${doctor.specialization}
                </option>
            `).join('');
    } catch (error) {
        console.error('Failed to load doctors');
    }
}

// Appointment form
document.getElementById('appointmentForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const doctor_id = document.getElementById('doctorSelect').value;
    const scheduled_time = document.getElementById('appointmentTime').value;
    const notes = document.getElementById('appointmentNotes').value;
    
    try {
        await HeartHeal.apiRequest('/appointments/book', {
            method: 'POST',
            body: JSON.stringify({ doctor_id, scheduled_time, notes })
        });
        
        HeartHeal.showSuccess('Appointment booked successfully!');
        HeartHeal.closeModal('bookAppointmentModal');
        document.getElementById('appointmentForm').reset();
        loadDashboard();
    } catch (error) {
        HeartHeal.showError(error.message || 'Failed to book appointment');
    }
});

// Load my appointments count
async function loadAppointmentCount() {
    try {
        const data = await HeartHeal.apiRequest('/appointments/my-appointments');
        document.getElementById('appointmentCount').textContent = data.appointments.length;
    } catch (error) {
        console.error('Failed to load appointments');
    }
}

// Initialize
loadDashboard();
loadDoctors();
loadAppointmentCount();
