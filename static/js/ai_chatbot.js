// AI Chatbot functionality
if (!HeartHeal.requireAuth()) {
    throw new Error('Not authenticated');
}

let conversationHistory = [];

// Check AI status on load
async function checkAIStatus() {
    try {
        const data = await HeartHeal.apiRequest('/ai/status');
        const statusEl = document.getElementById('chatStatus');
        
        if (data.enabled) {
            statusEl.textContent = '✅ AI Assistant Active - Powered by Google Gemini';
            statusEl.style.color = '#90EE90';
        } else {
            statusEl.textContent = '⚠️ Using Fallback Responses (Add Gemini API key for AI)';
            statusEl.style.color = '#FFD700';
        }
    } catch (error) {
        console.error('Error checking AI status:', error);
    }
}

// Send message
async function sendMessage() {
    const input = document.getElementById('messageInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Clear input
    input.value = '';
    
    // Add user message to chat
    addMessage(message, 'user');
    
    // Show typing indicator
    showTypingIndicator();
    
    // Disable send button
    const sendButton = document.getElementById('sendButton');
    sendButton.disabled = true;
    
    try {
        // Send to API
        const data = await HeartHeal.apiRequest('/ai/chat', {
            method: 'POST',
            body: JSON.stringify({
                message: message,
                history: conversationHistory
            })
        });
        
        // Hide typing indicator
        hideTypingIndicator();
        
        // Add bot response
        addMessage(data.response, 'bot');
        
        // Check for crisis
        if (data.is_crisis) {
            showCrisisWarning();
        }
        
        // Update conversation history
        conversationHistory.push(
            { role: 'user', content: message },
            { role: 'assistant', content: data.response }
        );
        
        // Keep only last 10 messages
        if (conversationHistory.length > 20) {
            conversationHistory = conversationHistory.slice(-20);
        }
        
    } catch (error) {
        hideTypingIndicator();
        addMessage('Sorry, I encountered an error. Please try again.', 'bot');
        HeartHeal.showError(error.message);
    } finally {
        sendButton.disabled = false;
        input.focus();
    }
}

// Add message to chat
function addMessage(text, sender) {
    const messagesContainer = document.getElementById('chatMessages');
    
    // Remove welcome message if exists
    const welcomeMsg = messagesContainer.querySelector('.welcome-message');
    if (welcomeMsg) {
        welcomeMsg.remove();
    }
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender === 'user' ? '👤' : '🤖';
    
    const content = document.createElement('div');
    content.className = 'message-content';
    
    // Format message text (preserve line breaks)
    const formattedText = text.replace(/\n/g, '<br>');
    content.innerHTML = formattedText;
    
    const time = document.createElement('div');
    time.className = 'message-time';
    time.textContent = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    content.appendChild(time);
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);
    
    messagesContainer.appendChild(messageDiv);
    
    // Scroll to bottom
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Show typing indicator
function showTypingIndicator() {
    const messagesContainer = document.getElementById('chatMessages');
    
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message bot';
    typingDiv.id = 'typingIndicator';
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = '🤖';
    
    const indicator = document.createElement('div');
    indicator.className = 'typing-indicator active';
    indicator.innerHTML = '<span></span><span></span><span></span>';
    
    typingDiv.appendChild(avatar);
    typingDiv.appendChild(indicator);
    
    messagesContainer.appendChild(typingDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Hide typing indicator
function hideTypingIndicator() {
    const indicator = document.getElementById('typingIndicator');
    if (indicator) {
        indicator.remove();
    }
}

// Show crisis warning
function showCrisisWarning() {
    const warning = document.getElementById('crisisWarning');
    warning.classList.add('active');
    
    setTimeout(() => {
        warning.classList.remove('active');
    }, 10000);
}

// Send quick reply
function sendQuickReply(message) {
    const input = document.getElementById('messageInput');
    input.value = message;
    sendMessage();
}

// Handle enter key
function handleKeyPress(event) {
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    checkAIStatus();
    document.getElementById('messageInput').focus();
    
    // Add initial greeting
    setTimeout(() => {
        const welcomeMsg = document.querySelector('.welcome-message');
        if (welcomeMsg) {
            // Keep welcome message visible
        }
    }, 500);
});

// Clear conversation
function clearConversation() {
    if (confirm('Clear conversation history?')) {
        conversationHistory = [];
        const messagesContainer = document.getElementById('chatMessages');
        messagesContainer.innerHTML = `
            <div class="welcome-message">
                <h2>Welcome! 👋</h2>
                <p>I'm your AI wellness assistant, here to support you 24/7.</p>
                <p>Feel free to share what's on your mind, and I'll do my best to help.</p>
            </div>
        `;
    }
}
