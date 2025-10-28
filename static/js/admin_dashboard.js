// Admin Dashboard logic
if (!HeartHeal.requireAuth()) {
    throw new Error('Not authenticated');
}

// Load stats
async function loadStats() {
    try {
        const data = await HeartHeal.apiRequest('/admin/stats');
        
        document.getElementById('totalUsers').textContent = data.total_users;
        document.getElementById('verifiedDoctors').textContent = data.verified_doctors;
        document.getElementById('pendingDoctors').textContent = data.pending_doctors;
        document.getElementById('totalPosts').textContent = data.total_posts;
    } catch (error) {
        HeartHeal.showError('Failed to load stats');
    }
}

// Load pending doctors
async function loadPendingDoctors() {
    try {
        const data = await HeartHeal.apiRequest('/admin/doctors/pending');
        const container = document.getElementById('pendingDoctorsList');
        
        if (data.pending_doctors.length === 0) {
            container.innerHTML = '<p style="color: var(--gray-600);">No pending verifications</p>';
            return;
        }
        
        container.innerHTML = data.pending_doctors.map(doctor => `
            <div style="border-bottom: 1px solid var(--gray-200); padding: 1rem 0;">
                <div class="flex justify-between items-center">
                    <div>
                        <p style="font-weight: 600; color: var(--primary-navy);">${doctor.name}</p>
                        <p style="font-size: 0.875rem; color: var(--gray-600);">
                            ${doctor.email} | ${doctor.specialization}
                        </p>
                        <p style="font-size: 0.875rem; color: var(--gray-600);">
                            License: ${doctor.license_number}
                        </p>
                        <p style="font-size: 0.75rem; color: var(--gray-600);">
                            Registered: ${HeartHeal.formatDate(doctor.created_at)}
                        </p>
                    </div>
                    <div>
                        <button class="btn btn-sm btn-primary" onclick="verifyDoctor('${doctor.id}')">
                            ✓ Verify
                        </button>
                    </div>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Failed to load pending doctors');
    }
}

// Verify doctor
async function verifyDoctor(doctorId) {
    if (!confirm('Are you sure you want to verify this doctor?')) return;
    
    try {
        await HeartHeal.apiRequest(`/admin/doctors/${doctorId}/verify`, {
            method: 'PUT'
        });
        
        HeartHeal.showSuccess('Doctor verified successfully!');
        loadPendingDoctors();
        loadStats();
        loadAllDoctors();
    } catch (error) {
        HeartHeal.showError('Failed to verify doctor');
    }
}

// Load all users
async function loadAllUsers() {
    try {
        const data = await HeartHeal.apiRequest('/admin/users');
        const container = document.getElementById('usersList');
        
        if (data.users.length === 0) {
            container.innerHTML = '<p style="color: var(--gray-600);">No users yet</p>';
            return;
        }
        
        container.innerHTML = data.users.slice(0, 10).map(user => `
            <div style="border-bottom: 1px solid var(--gray-200); padding: 0.75rem 0;">
                <p style="font-weight: 600; font-size: 0.875rem;">${user.name}</p>
                <p style="font-size: 0.75rem; color: var(--gray-600);">
                    ${user.email}
                </p>
                <p style="font-size: 0.75rem; color: var(--gray-600);">
                    Joined: ${HeartHeal.formatDate(user.created_at)}
                </p>
            </div>
        `).join('');
    } catch (error) {
        console.error('Failed to load users');
    }
}

// Load all doctors
async function loadAllDoctors() {
    try {
        const data = await HeartHeal.apiRequest('/admin/doctors');
        const container = document.getElementById('doctorsList');
        
        if (data.doctors.length === 0) {
            container.innerHTML = '<p style="color: var(--gray-600);">No doctors yet</p>';
            return;
        }
        
        container.innerHTML = data.doctors.slice(0, 10).map(doctor => `
            <div style="border-bottom: 1px solid var(--gray-200); padding: 0.75rem 0;">
                <div class="flex justify-between items-center">
                    <div>
                        <p style="font-weight: 600; font-size: 0.875rem;">${doctor.name}</p>
                        <p style="font-size: 0.75rem; color: var(--gray-600);">
                            ${doctor.specialization}
                        </p>
                        <p style="font-size: 0.75rem; color: var(--gray-600);">
                            Consultations: ${doctor.total_consultations}
                        </p>
                    </div>
                    <span class="badge badge-${doctor.is_verified ? 'success' : 'warning'}">
                        ${doctor.is_verified ? 'Verified' : 'Pending'}
                    </span>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Failed to load doctors');
    }
}

// Load reported posts
async function loadReportedPosts() {
    try {
        const data = await HeartHeal.apiRequest('/admin/posts/reported');
        const container = document.getElementById('reportedPostsList');
        
        if (data.reported_posts.length === 0) {
            container.innerHTML = '<p style="color: var(--gray-600);">No reported posts</p>';
            return;
        }
        
        container.innerHTML = data.reported_posts.map(post => `
            <div style="border-bottom: 1px solid var(--gray-200); padding: 1rem 0;">
                <div class="flex justify-between items-center">
                    <div style="flex: 1;">
                        <p style="font-weight: 600; color: var(--primary-navy); margin-bottom: 0.5rem;">
                            ${post.author}
                        </p>
                        <p style="margin-bottom: 0.5rem;">${post.content}</p>
                        <p style="font-size: 0.75rem; color: var(--gray-600);">
                            ${HeartHeal.formatDate(post.created_at)}
                        </p>
                    </div>
                    <div>
                        <button class="btn btn-sm btn-error" onclick="deletePost('${post.id}')">
                            Delete
                        </button>
                    </div>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Failed to load reported posts');
    }
}

// Delete post
async function deletePost(postId) {
    if (!confirm('Are you sure you want to delete this post?')) return;
    
    try {
        await HeartHeal.apiRequest(`/admin/posts/${postId}`, {
            method: 'DELETE'
        });
        
        HeartHeal.showSuccess('Post deleted successfully!');
        loadReportedPosts();
        loadStats();
    } catch (error) {
        HeartHeal.showError('Failed to delete post');
    }
}

// Initialize
loadStats();
loadPendingDoctors();
loadAllUsers();
loadAllDoctors();
loadReportedPosts();

// Make functions global
window.verifyDoctor = verifyDoctor;
window.deletePost = deletePost;
