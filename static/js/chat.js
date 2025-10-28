// Chat page logic
if (!HeartHeal.requireAuth()) {
    throw new Error('Not authenticated');
}

const userData = HeartHeal.getUserData();
let currentChatUserId = null;
let socket = null;

// Initialize Socket.IO
function initSocket() {
    socket = io();
    
    socket.on('connect', () => {
        console.log('Connected to chat server');
    });
    
    socket.on('new_message', (data) => {
        if (data.sender_id === currentChatUserId || data.receiver_id === currentChatUserId) {
            displayMessage(data);
        }
        loadConversations();
    });
    
    socket.on('user_typing', (data) => {
        // Handle typing indicator
        console.log('User typing:', data);
    });
}

// Load conversations
async function loadConversations() {
    try {
        const data = await HeartHeal.apiRequest('/messages/conversations');
        const container = document.getElementById('conversationsList');
        
        if (data.conversations.length === 0) {
            container.innerHTML = '<p style="color: var(--gray-600); font-size: 0.875rem;">No conversations yet</p>';
            return;
        }
        
        container.innerHTML = data.conversations.map(conv => `
            <div class="conversation-item" onclick="openChat('${conv.other_user_id}', '${conv.other_user_name}')">
                <p style="font-weight: 600; margin-bottom: 0.25rem;">${conv.other_user_name}</p>
                <p style="font-size: 0.875rem; color: var(--gray-600); overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">
                    ${conv.last_message.content}
                </p>
                <p style="font-size: 0.75rem; color: var(--gray-600); margin-top: 0.25rem;">
                    ${HeartHeal.formatRelativeTime(conv.last_message.created_at)}
                </p>
            </div>
        `).join('');
    } catch (error) {
        console.error('Failed to load conversations');
    }
}

// Open chat with user
async function openChat(userId, userName) {
    currentChatUserId = userId;
    
    // Update header
    document.getElementById('chatHeaderName').textContent = userName;
    
    // Show input area
    document.getElementById('chatInputArea').style.display = 'flex';
    
    // Join chat room
    const room = [userData.id, userId].sort().join('_');
    socket.emit('join_chat', { room });
    
    // Load messages
    await loadMessages(userId);
    
    // Update active conversation
    document.querySelectorAll('.conversation-item').forEach(item => {
        item.classList.remove('active');
    });
    event.target.closest('.conversation-item')?.classList.add('active');
}

// Load messages
async function loadMessages(userId) {
    try {
        const data = await HeartHeal.apiRequest(`/messages/conversation/${userId}`);
        const container = document.getElementById('chatMessages');
        
        if (data.messages.length === 0) {
            container.innerHTML = '<div class="text-center" style="color: var(--gray-600); padding: 2rem;">No messages yet. Start the conversation!</div>';
            return;
        }
        
        container.innerHTML = data.messages.map(msg => {
            const isSent = msg.sender_id === userData.id;
            return `
                <div class="message ${isSent ? 'sent' : 'received'}">
                    <div class="message-bubble">
                        ${msg.content}
                    </div>
                    <div class="message-time">
                        ${HeartHeal.formatRelativeTime(msg.created_at)}
                    </div>
                </div>
            `;
        }).join('');
        
        // Scroll to bottom
        container.scrollTop = container.scrollHeight;
    } catch (error) {
        console.error('Failed to load messages');
    }
}

// Display new message
function displayMessage(message) {
    const container = document.getElementById('chatMessages');
    const isSent = message.sender_id === userData.id;
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isSent ? 'sent' : 'received'}`;
    messageDiv.innerHTML = `
        <div class="message-bubble">
            ${message.content}
        </div>
        <div class="message-time">
            Just now
        </div>
    `;
    
    container.appendChild(messageDiv);
    container.scrollTop = container.scrollHeight;
}

// Send message
async function sendMessage() {
    const input = document.getElementById('messageInput');
    const content = input.value.trim();
    
    if (!content || !currentChatUserId) return;
    
    try {
        // Send via Socket.IO for real-time
        socket.emit('send_message', {
            sender_id: userData.id,
            receiver_id: currentChatUserId,
            content: content
        });
        
        input.value = '';
    } catch (error) {
        HeartHeal.showError('Failed to send message');
    }
}

// Event listeners
document.getElementById('sendMessageBtn').addEventListener('click', sendMessage);

document.getElementById('messageInput').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// Typing indicator
document.getElementById('messageInput').addEventListener('input', () => {
    if (currentChatUserId) {
        const room = [userData.id, currentChatUserId].sort().join('_');
        socket.emit('typing', { room, user_id: userData.id });
    }
});

// Initialize
initSocket();
loadConversations();

// Make function global
window.openChat = openChat;
