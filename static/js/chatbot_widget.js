// Floating AI Chatbot Widget
class ChatbotWidget {
    constructor() {
        this.isOpen = false;
        this.conversationHistory = [];
        this.init();
    }

    init() {
        // Create widget HTML
        this.createWidget();
        // Add event listeners
        this.attachEventListeners();
        // Check if user is authenticated
        if (HeartHeal.isAuthenticated()) {
            this.checkAIStatus();
        }
    }

    createWidget() {
        const widgetHTML = `
            <div id="chatbot-widget" class="chatbot-widget">
                <!-- Floating Button -->
                <button id="chatbot-toggle" class="chatbot-toggle" title="Chat with AI Assistant">
                    <span class="chatbot-icon">🤖</span>
                    <span class="chatbot-pulse"></span>
                </button>

                <!-- Chat Window -->
                <div id="chatbot-window" class="chatbot-window">
                    <div class="chatbot-header">
                        <div class="chatbot-header-content">
                            <span class="chatbot-avatar">🤖</span>
                            <div>
                                <h4>AI Assistant</h4>
                                <p id="chatbot-status">Online</p>
                            </div>
                        </div>
                        <button id="chatbot-close" class="chatbot-close-btn">✕</button>
                    </div>

                    <div class="chatbot-messages" id="chatbot-messages">
                        <div class="chatbot-welcome">
                            <div class="chatbot-avatar-large">🤖</div>
                            <h3>Hi! I'm your AI wellness assistant</h3>
                            <p>How can I support you today?</p>
                        </div>
                    </div>

                    <div class="chatbot-quick-replies" id="chatbot-quick-replies">
                        <button class="chatbot-quick-btn" data-message="I need someone to talk to">💬 Need to talk</button>
                        <button class="chatbot-quick-btn" data-message="I'm feeling anxious">😰 Anxious</button>
                        <button class="chatbot-quick-btn" data-message="I'm feeling sad">😢 Sad</button>
                    </div>

                    <div class="chatbot-input-area">
                        <input 
                            type="text" 
                            id="chatbot-input" 
                            class="chatbot-input" 
                            placeholder="Type your message..."
                            autocomplete="off"
                        />
                        <button id="chatbot-send" class="chatbot-send-btn">
                            <span>➤</span>
                        </button>
                    </div>
                </div>
            </div>

            <style>
                .chatbot-widget {
                    position: fixed;
                    bottom: 20px;
                    right: 20px;
                    z-index: 9999;
                    font-family: 'Poppins', sans-serif;
                }

                .chatbot-toggle {
                    width: 60px;
                    height: 60px;
                    border-radius: 50%;
                    background: linear-gradient(135deg, #FFB6C1, #FF69B4);
                    border: none;
                    cursor: pointer;
                    box-shadow: 0 4px 20px rgba(255, 105, 180, 0.4);
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    position: relative;
                    transition: all 0.3s ease;
                }

                .chatbot-toggle:hover {
                    transform: scale(1.1);
                    box-shadow: 0 6px 30px rgba(255, 105, 180, 0.6);
                }

                .chatbot-icon {
                    font-size: 28px;
                    animation: bounce 2s infinite;
                }

                @keyframes bounce {
                    0%, 100% { transform: translateY(0); }
                    50% { transform: translateY(-5px); }
                }

                .chatbot-pulse {
                    position: absolute;
                    width: 100%;
                    height: 100%;
                    border-radius: 50%;
                    background: rgba(255, 105, 180, 0.4);
                    animation: pulse 2s infinite;
                }

                @keyframes pulse {
                    0% {
                        transform: scale(1);
                        opacity: 1;
                    }
                    100% {
                        transform: scale(1.5);
                        opacity: 0;
                    }
                }

                .chatbot-window {
                    position: absolute;
                    bottom: 80px;
                    right: 0;
                    width: 380px;
                    height: 550px;
                    background: white;
                    border-radius: 20px;
                    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
                    display: none;
                    flex-direction: column;
                    overflow: hidden;
                    animation: slideUp 0.3s ease;
                }

                .chatbot-window.open {
                    display: flex;
                }

                @keyframes slideUp {
                    from {
                        opacity: 0;
                        transform: translateY(20px);
                    }
                    to {
                        opacity: 1;
                        transform: translateY(0);
                    }
                }

                .chatbot-header {
                    background: linear-gradient(135deg, #FFB6C1, #FF69B4);
                    color: white;
                    padding: 15px;
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                }

                .chatbot-header-content {
                    display: flex;
                    align-items: center;
                    gap: 10px;
                }

                .chatbot-avatar {
                    font-size: 24px;
                }

                .chatbot-header h4 {
                    margin: 0;
                    font-size: 16px;
                    font-weight: 600;
                }

                .chatbot-header p {
                    margin: 0;
                    font-size: 12px;
                    opacity: 0.9;
                }

                .chatbot-close-btn {
                    background: none;
                    border: none;
                    color: white;
                    font-size: 24px;
                    cursor: pointer;
                    padding: 0;
                    width: 30px;
                    height: 30px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    border-radius: 50%;
                    transition: background 0.3s;
                }

                .chatbot-close-btn:hover {
                    background: rgba(255, 255, 255, 0.2);
                }

                .chatbot-messages {
                    flex: 1;
                    overflow-y: auto;
                    padding: 20px;
                    background: #f8f9fa;
                }

                .chatbot-welcome {
                    text-align: center;
                    padding: 20px;
                }

                .chatbot-avatar-large {
                    font-size: 48px;
                    margin-bottom: 10px;
                }

                .chatbot-welcome h3 {
                    margin: 10px 0;
                    color: #FF69B4;
                    font-size: 18px;
                }

                .chatbot-welcome p {
                    color: #666;
                    font-size: 14px;
                }

                .chatbot-message {
                    margin-bottom: 15px;
                    display: flex;
                    gap: 8px;
                    animation: fadeIn 0.3s ease;
                }

                @keyframes fadeIn {
                    from { opacity: 0; transform: translateY(10px); }
                    to { opacity: 1; transform: translateY(0); }
                }

                .chatbot-message.user {
                    flex-direction: row-reverse;
                }

                .chatbot-message-avatar {
                    width: 32px;
                    height: 32px;
                    border-radius: 50%;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 16px;
                    flex-shrink: 0;
                }

                .chatbot-message.user .chatbot-message-avatar {
                    background: linear-gradient(135deg, #667eea, #764ba2);
                }

                .chatbot-message.bot .chatbot-message-avatar {
                    background: linear-gradient(135deg, #FFB6C1, #FF69B4);
                }

                .chatbot-message-content {
                    max-width: 70%;
                    padding: 10px 15px;
                    border-radius: 15px;
                    font-size: 14px;
                    line-height: 1.5;
                }

                .chatbot-message.user .chatbot-message-content {
                    background: linear-gradient(135deg, #667eea, #764ba2);
                    color: white;
                    border-bottom-right-radius: 5px;
                }

                .chatbot-message.bot .chatbot-message-content {
                    background: white;
                    color: #333;
                    border-bottom-left-radius: 5px;
                    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.05);
                }

                .chatbot-typing {
                    display: none;
                    padding: 10px 15px;
                    background: white;
                    border-radius: 15px;
                    width: fit-content;
                    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.05);
                }

                .chatbot-typing.active {
                    display: block;
                }

                .chatbot-typing span {
                    height: 8px;
                    width: 8px;
                    background: #FFB6C1;
                    border-radius: 50%;
                    display: inline-block;
                    margin: 0 2px;
                    animation: typingBounce 1.4s infinite ease-in-out both;
                }

                .chatbot-typing span:nth-child(1) { animation-delay: -0.32s; }
                .chatbot-typing span:nth-child(2) { animation-delay: -0.16s; }

                @keyframes typingBounce {
                    0%, 80%, 100% { transform: scale(0); }
                    40% { transform: scale(1); }
                }

                .chatbot-quick-replies {
                    padding: 10px 15px;
                    display: flex;
                    gap: 8px;
                    overflow-x: auto;
                    background: white;
                    border-top: 1px solid #e0e0e0;
                }

                .chatbot-quick-btn {
                    padding: 6px 12px;
                    background: white;
                    border: 2px solid #FFB6C1;
                    border-radius: 15px;
                    color: #FF69B4;
                    font-size: 12px;
                    cursor: pointer;
                    white-space: nowrap;
                    transition: all 0.3s;
                }

                .chatbot-quick-btn:hover {
                    background: #FFB6C1;
                    color: white;
                }

                .chatbot-input-area {
                    padding: 15px;
                    background: white;
                    border-top: 1px solid #e0e0e0;
                    display: flex;
                    gap: 10px;
                }

                .chatbot-input {
                    flex: 1;
                    padding: 10px 15px;
                    border: 2px solid #e0e0e0;
                    border-radius: 20px;
                    font-size: 14px;
                    outline: none;
                    transition: border-color 0.3s;
                }

                .chatbot-input:focus {
                    border-color: #FFB6C1;
                }

                .chatbot-send-btn {
                    width: 40px;
                    height: 40px;
                    border-radius: 50%;
                    background: linear-gradient(135deg, #FFB6C1, #FF69B4);
                    border: none;
                    color: white;
                    font-size: 16px;
                    cursor: pointer;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    transition: all 0.3s;
                }

                .chatbot-send-btn:hover {
                    transform: scale(1.1);
                }

                .chatbot-send-btn:disabled {
                    opacity: 0.5;
                    cursor: not-allowed;
                }

                @media (max-width: 768px) {
                    .chatbot-window {
                        width: calc(100vw - 40px);
                        height: calc(100vh - 100px);
                        bottom: 80px;
                        right: 20px;
                    }
                }
            </style>
        `;

        document.body.insertAdjacentHTML('beforeend', widgetHTML);
    }

    attachEventListeners() {
        const toggleBtn = document.getElementById('chatbot-toggle');
        const closeBtn = document.getElementById('chatbot-close');
        const sendBtn = document.getElementById('chatbot-send');
        const input = document.getElementById('chatbot-input');
        const quickBtns = document.querySelectorAll('.chatbot-quick-btn');

        toggleBtn.addEventListener('click', () => this.toggleChat());
        closeBtn.addEventListener('click', () => this.closeChat());
        sendBtn.addEventListener('click', () => this.sendMessage());
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.sendMessage();
        });

        quickBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                const message = btn.getAttribute('data-message');
                this.sendQuickReply(message);
            });
        });
    }

    toggleChat() {
        const window = document.getElementById('chatbot-window');
        this.isOpen = !this.isOpen;
        
        if (this.isOpen) {
            window.classList.add('open');
            document.getElementById('chatbot-input').focus();
        } else {
            window.classList.remove('open');
        }
    }

    closeChat() {
        this.isOpen = false;
        document.getElementById('chatbot-window').classList.remove('open');
    }

    async checkAIStatus() {
        try {
            const data = await HeartHeal.apiRequest('/ai/status');
            const statusEl = document.getElementById('chatbot-status');
            statusEl.textContent = data.enabled ? 'AI Active' : 'Online';
        } catch (error) {
            console.error('Error checking AI status:', error);
        }
    }

    async sendMessage() {
        const input = document.getElementById('chatbot-input');
        const message = input.value.trim();
        
        if (!message) return;

        // Check authentication
        if (!HeartHeal.isAuthenticated()) {
            this.addMessage('Please login to chat with the AI assistant.', 'bot');
            setTimeout(() => {
                window.location.href = '/login';
            }, 2000);
            return;
        }

        input.value = '';
        this.addMessage(message, 'user');
        this.showTyping();

        const sendBtn = document.getElementById('chatbot-send');
        sendBtn.disabled = true;

        try {
            const data = await HeartHeal.apiRequest('/ai/chat', {
                method: 'POST',
                body: JSON.stringify({
                    message: message,
                    history: this.conversationHistory
                })
            });

            this.hideTyping();
            this.addMessage(data.response, 'bot');

            this.conversationHistory.push(
                { role: 'user', content: message },
                { role: 'assistant', content: data.response }
            );

            if (this.conversationHistory.length > 20) {
                this.conversationHistory = this.conversationHistory.slice(-20);
            }

        } catch (error) {
            this.hideTyping();
            this.addMessage('Sorry, I encountered an error. Please try again.', 'bot');
        } finally {
            sendBtn.disabled = false;
            input.focus();
        }
    }

    sendQuickReply(message) {
        document.getElementById('chatbot-input').value = message;
        this.sendMessage();
    }

    addMessage(text, sender) {
        const messagesContainer = document.getElementById('chatbot-messages');
        
        // Remove welcome message
        const welcome = messagesContainer.querySelector('.chatbot-welcome');
        if (welcome) welcome.remove();

        const messageDiv = document.createElement('div');
        messageDiv.className = `chatbot-message ${sender}`;

        const avatar = document.createElement('div');
        avatar.className = 'chatbot-message-avatar';
        avatar.textContent = sender === 'user' ? '👤' : '🤖';

        const content = document.createElement('div');
        content.className = 'chatbot-message-content';
        content.innerHTML = text.replace(/\n/g, '<br>');

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(content);
        messagesContainer.appendChild(messageDiv);

        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    showTyping() {
        const messagesContainer = document.getElementById('chatbot-messages');
        const typingDiv = document.createElement('div');
        typingDiv.className = 'chatbot-message bot';
        typingDiv.id = 'chatbot-typing-indicator';

        const avatar = document.createElement('div');
        avatar.className = 'chatbot-message-avatar';
        avatar.textContent = '🤖';

        const typing = document.createElement('div');
        typing.className = 'chatbot-typing active';
        typing.innerHTML = '<span></span><span></span><span></span>';

        typingDiv.appendChild(avatar);
        typingDiv.appendChild(typing);
        messagesContainer.appendChild(typingDiv);

        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    hideTyping() {
        const typing = document.getElementById('chatbot-typing-indicator');
        if (typing) typing.remove();
    }
}

// Initialize widget when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
        new ChatbotWidget();
    });
} else {
    new ChatbotWidget();
}
