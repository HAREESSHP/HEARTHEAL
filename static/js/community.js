// Community page logic
if (!HeartHeal.requireAuth()) {
    throw new Error('Not authenticated');
}

let currentCategory = '';

// Load categories
async function loadCategories() {
    try {
        const data = await HeartHeal.apiRequest('/community/categories');
        const select = document.getElementById('categoryFilter');
        const postSelect = document.getElementById('postCategory');
        
        const options = data.categories.map(cat => 
            `<option value="${cat}">${cat}</option>`
        ).join('');
        
        select.innerHTML = '<option value="">All Categories</option>' + options;
        postSelect.innerHTML = options;
    } catch (error) {
        console.error('Failed to load categories');
    }
}

// Load posts
async function loadPosts(category = '') {
    const container = document.getElementById('postsContainer');
    container.innerHTML = '<div class="spinner"></div>';
    
    try {
        const endpoint = category ? `/community/posts?category=${encodeURIComponent(category)}` : '/community/posts';
        const data = await HeartHeal.apiRequest(endpoint);
        
        if (data.posts.length === 0) {
            container.innerHTML = `
                <div class="card text-center">
                    <p style="color: var(--gray-600);">No posts yet. Be the first to share!</p>
                </div>
            `;
            return;
        }
        
        container.innerHTML = data.posts.map(post => `
            <div class="card mb-3">
                <div class="flex justify-between items-center mb-2">
                    <div>
                        <p style="font-weight: 600; color: var(--primary-navy);">
                            ${post.is_anonymous ? '🔒 Anonymous' : post.author}
                        </p>
                        <span class="badge badge-primary">${post.category}</span>
                    </div>
                    <p style="font-size: 0.875rem; color: var(--gray-600);">
                        ${HeartHeal.formatRelativeTime(post.created_at)}
                    </p>
                </div>
                <p style="margin: 1rem 0;">${post.content}</p>
                <div class="flex gap-3" style="border-top: 1px solid var(--gray-200); padding-top: 1rem; flex-wrap: wrap;">
                    <button class="btn btn-sm btn-outline" onclick="likePost('${post.id}')">
                        ❤️ ${post.likes}
                    </button>
                    <button class="btn btn-sm btn-outline" onclick="viewPost('${post.id}')">
                        💬 ${post.comments.length} Comments
                    </button>
                    ${!post.is_anonymous ? `
                        <button class="btn btn-sm" style="background: linear-gradient(135deg, #10b981, #059669); color: white;" onclick="connectWithUser('${post.user_id}', '${post.author}')">
                            💬 Connect & Chat
                        </button>
                    ` : ''}
                    <button class="btn btn-sm btn-outline" onclick="reportPost('${post.id}')">
                        🚩 Report
                    </button>
                </div>
            </div>
        `).join('');
    } catch (error) {
        container.innerHTML = '<div class="alert alert-error">Failed to load posts</div>';
    }
}

// Create post
document.getElementById('createPostForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const content = document.getElementById('postContent').value;
    const category = document.getElementById('postCategory').value;
    const is_anonymous = document.getElementById('postAnonymous').checked;
    
    try {
        await HeartHeal.apiRequest('/community/posts', {
            method: 'POST',
            body: JSON.stringify({ content, category, is_anonymous })
        });
        
        HeartHeal.showSuccess('Post created successfully!');
        HeartHeal.closeModal('createPostModal');
        document.getElementById('createPostForm').reset();
        loadPosts(currentCategory);
    } catch (error) {
        HeartHeal.showError('Failed to create post');
    }
});

// Like post
async function likePost(postId) {
    try {
        await HeartHeal.apiRequest(`/community/posts/${postId}/like`, {
            method: 'POST'
        });
        loadPosts(currentCategory);
    } catch (error) {
        HeartHeal.showError('Failed to like post');
    }
}

// View post details
async function viewPost(postId) {
    try {
        const data = await HeartHeal.apiRequest(`/community/posts?limit=100`);
        const post = data.posts.find(p => p.id === postId);
        
        if (!post) return;
        
        const content = document.getElementById('postDetailContent');
        content.innerHTML = `
            <div style="margin-bottom: 1.5rem;">
                <div class="flex justify-between items-center mb-2">
                    <p style="font-weight: 600; color: var(--primary-navy);">
                        ${post.is_anonymous ? '🔒 ' + post.author : post.author}
                    </p>
                    <span class="badge badge-primary">${post.category}</span>
                </div>
                <p style="margin: 1rem 0;">${post.content}</p>
                <p style="font-size: 0.875rem; color: var(--gray-600);">
                    ${HeartHeal.formatDate(post.created_at)}
                </p>
            </div>
            
            <div style="border-top: 2px solid var(--gray-200); padding-top: 1rem;">
                <h4 style="margin-bottom: 1rem;">Comments (${post.comments.length})</h4>
                <div id="commentsList">
                    ${post.comments.length === 0 ? 
                        '<p style="color: var(--gray-600);">No comments yet. Be the first!</p>' :
                        post.comments.map(comment => `
                            <div style="border-bottom: 1px solid var(--gray-200); padding: 0.75rem 0;">
                                <p style="font-weight: 600; font-size: 0.875rem; color: var(--primary-navy);">
                                    ${comment.is_anonymous ? 'Anonymous' : 'User'}
                                </p>
                                <p style="margin-top: 0.25rem;">${comment.comment}</p>
                                <p style="font-size: 0.75rem; color: var(--gray-600); margin-top: 0.25rem;">
                                    ${HeartHeal.formatRelativeTime(comment.created_at)}
                                </p>
                            </div>
                        `).join('')
                    }
                </div>
                
                <form id="commentForm" style="margin-top: 1rem;">
                    <div class="form-group">
                        <textarea class="form-input" id="commentText" placeholder="Add a comment..." required></textarea>
                    </div>
                    <div class="form-group">
                        <label style="display: flex; align-items: center; gap: 0.5rem;">
                            <input type="checkbox" id="commentAnonymous" checked>
                            <span>Comment anonymously</span>
                        </label>
                    </div>
                    <button type="submit" class="btn btn-primary">Post Comment</button>
                </form>
            </div>
        `;
        
        document.getElementById('commentForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const comment = document.getElementById('commentText').value;
            const is_anonymous = document.getElementById('commentAnonymous').checked;
            
            try {
                await HeartHeal.apiRequest(`/community/posts/${postId}/comment`, {
                    method: 'POST',
                    body: JSON.stringify({ comment, is_anonymous })
                });
                
                HeartHeal.showSuccess('Comment added!');
                viewPost(postId);
                loadPosts(currentCategory);
            } catch (error) {
                HeartHeal.showError('Failed to add comment');
            }
        });
        
        HeartHeal.openModal('postDetailModal');
    } catch (error) {
        HeartHeal.showError('Failed to load post details');
    }
}

// Report post
async function reportPost(postId) {
    if (!confirm('Are you sure you want to report this post?')) return;
    
    try {
        await HeartHeal.apiRequest(`/community/posts/${postId}/report`, {
            method: 'POST'
        });
        HeartHeal.showSuccess('Post reported. Our team will review it.');
    } catch (error) {
        HeartHeal.showError('Failed to report post');
    }
}

// Category filter
document.getElementById('categoryFilter').addEventListener('change', (e) => {
    currentCategory = e.target.value;
    loadPosts(currentCategory);
});

// Initialize
loadCategories();
loadPosts();

// Connect with user and start chat
function connectWithUser(userId, userName) {
    // Store the user info in localStorage for the chat page
    localStorage.setItem('chatWithUser', JSON.stringify({
        userId: userId,
        userName: userName
    }));
    
    // Show confirmation
    if (confirm(`Would you like to start a chat with ${userName}?`)) {
        // Redirect to chat page
        window.location.href = '/chat';
    }
}

// Make functions global
window.likePost = likePost;
window.viewPost = viewPost;
window.reportPost = reportPost;
window.connectWithUser = connectWithUser;
