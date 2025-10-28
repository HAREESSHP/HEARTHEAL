// HeartHeal - Main JavaScript

// API Base URL
const API_URL = window.location.origin + '/api';

// Auth Helper Functions
function getToken() {
    return localStorage.getItem('access_token');
}

function setToken(token) {
    localStorage.setItem('access_token', token);
}

function removeToken() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user_data');
}

function getUserData() {
    const data = localStorage.getItem('user_data');
    return data ? JSON.parse(data) : null;
}

function setUserData(data) {
    localStorage.setItem('user_data', JSON.stringify(data));
}

function isAuthenticated() {
    return !!getToken();
}

function requireAuth() {
    if (!isAuthenticated()) {
        window.location.href = '/login';
        return false;
    }
    return true;
}

// Redirect flag to prevent loops
let isRedirecting = false;

// API Request Helper
async function apiRequest(endpoint, options = {}) {
    const token = getToken();
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers
    };
    
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }
    
    try {
        const response = await fetch(`${API_URL}${endpoint}`, {
            ...options,
            headers
        });
        
        // Handle 401 Unauthorized
        if (response.status === 401) {
            if (!isRedirecting) {
                isRedirecting = true;
                removeToken();
                window.location.href = '/login';
            }
            throw new Error('Unauthorized');
        }
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || data.msg || 'Request failed');
        }
        
        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// Alert Functions
function showAlert(message, type = 'success') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    }
}

function showError(message) {
    showAlert(message, 'error');
}

function showSuccess(message) {
    showAlert(message, 'success');
}

// Modal Functions
function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.add('active');
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.remove('active');
    }
}

// Format Date
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Format Relative Time
function formatRelativeTime(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const diff = now - date;
    
    const minutes = Math.floor(diff / 60000);
    const hours = Math.floor(diff / 3600000);
    const days = Math.floor(diff / 86400000);
    
    if (minutes < 1) return 'Just now';
    if (minutes < 60) return `${minutes}m ago`;
    if (hours < 24) return `${hours}h ago`;
    if (days < 7) return `${days}d ago`;
    
    return formatDate(dateString);
}

// Logout Function
function logout() {
    removeToken();
    window.location.href = '/';
}

// Update Navbar with User Info
function updateNavbar() {
    const userData = getUserData();
    const navbar = document.querySelector('.navbar-menu');
    
    if (userData && navbar) {
        const userRole = userData.role;
        
        // Add user-specific menu items
        const menuItems = [];
        
        if (userRole === 'user') {
            menuItems.push(
                `<li><a href="/dashboard">Dashboard</a></li>`,
                `<li><a href="/community">Community</a></li>`,
                `<li><a href="/chat">Messages</a></li>`
            );
        } else if (userRole === 'doctor') {
            menuItems.push(
                `<li><a href="/doctor-dashboard">Dashboard</a></li>`,
                `<li><a href="/chat">Messages</a></li>`
            );
        } else if (userRole === 'admin') {
            menuItems.push(
                `<li><a href="/admin-dashboard">Admin</a></li>`
            );
        }
        
        menuItems.push(
            `<li><span style="color: var(--primary-pink);">${userData.name}</span></li>`,
            `<li><a href="#" onclick="logout()">Logout</a></li>`
        );
        
        navbar.innerHTML = menuItems.join('');
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    updateNavbar();
    
    // Close modals when clicking outside
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.classList.remove('active');
            }
        });
    });
});

// Export functions for use in other files
window.HeartHeal = {
    apiRequest,
    getToken,
    setToken,
    removeToken,
    getUserData,
    setUserData,
    isAuthenticated,
    requireAuth,
    showAlert,
    showError,
    showSuccess,
    openModal,
    closeModal,
    formatDate,
    formatRelativeTime,
    logout,
    updateNavbar
};
