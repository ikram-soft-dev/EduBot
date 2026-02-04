class ChatApp {
    constructor() {
        this.messagesContainer = document.getElementById('chat-messages');
        this.messageInput = document.getElementById('message-input');
        this.sendBtn = document.getElementById('send-btn');
        this.newChatBtn = document.getElementById('new-chat-btn');
        this.historyList = document.getElementById('history-list');
        this.sidebar = document.getElementById('sidebar');
        this.toggleBtn = document.getElementById('toggle-sidebar');
        this.currentSessionId = null;
        
        this.init();
    }
    
    init() {
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.sendMessage();
        });
        this.newChatBtn.addEventListener('click', () => this.newChat());
        this.toggleBtn.addEventListener('click', () => this.toggleSidebar());
        
        this.loadHistory();
        this.addMessage('bot', 'Hello! I\'m EduBot Pro, your professional AI tutor. How can I help you today?');
    }
    
    async sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message) return;
        
        this.addMessage('user', message);
        this.messageInput.value = '';
        this.setLoading(true);
        
        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                this.addMessage('bot', data.response);
                this.currentSessionId = data.session_id;
                this.loadHistory();
            } else {
                this.addMessage('bot', data.error || 'Sorry, something went wrong.');
            }
        } catch (error) {
            this.addMessage('bot', 'Connection error. Please try again.');
        } finally {
            this.setLoading(false);
        }
    }
    
    async newChat() {
        try {
            await fetch('/api/new-session', { method: 'POST' });
            this.messagesContainer.innerHTML = '';
            this.currentSessionId = null;
            this.addMessage('bot', 'New session started! I\'m EduBot Pro. How can I help you?');
            this.loadHistory();
        } catch (error) {
            console.error('Failed to start new session:', error);
        }
    }
    
    async loadHistory() {
        try {
            const response = await fetch('/api/history');
            const data = await response.json();
            this.renderHistory(data.sessions);
        } catch (error) {
            console.error('Failed to load history:', error);
        }
    }
    
    renderHistory(sessions) {
        this.historyList.innerHTML = '';
        sessions.forEach(session => {
            const item = document.createElement('div');
            item.className = `history-item ${session.id === this.currentSessionId ? 'active' : ''}`;
            item.innerHTML = `
                <span class="history-title">${this.escapeHtml(session.title)}</span>
                <button class="delete-btn" onclick="chatApp.deleteSession('${session.id}')">×</button>
            `;
            item.addEventListener('click', (e) => {
                if (!e.target.classList.contains('delete-btn')) {
                    this.loadSession(session.id);
                }
            });
            this.historyList.appendChild(item);
        });
    }
    
    async loadSession(sessionId) {
        try {
            const response = await fetch(`/api/history/${sessionId}`);
            const data = await response.json();
            
            this.messagesContainer.innerHTML = '';
            this.currentSessionId = sessionId;
            
            data.messages.forEach(msg => {
                this.addMessage(msg.role === 'user' ? 'user' : 'bot', msg.content);
            });
            
            this.loadHistory();
        } catch (error) {
            console.error('Failed to load session:', error);
        }
    }
    
    async deleteSession(sessionId) {
        if (confirm('Delete this conversation?')) {
            try {
                await fetch(`/api/history/${sessionId}`, { method: 'DELETE' });
                if (sessionId === this.currentSessionId) {
                    this.newChat();
                } else {
                    this.loadHistory();
                }
            } catch (error) {
                console.error('Failed to delete session:', error);
            }
        }
    }
    
    toggleSidebar() {
        this.sidebar.classList.toggle('open');
    }
    
    addMessage(sender, content) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}`;
        
        messageDiv.innerHTML = `
            <div class="message-content">${this.escapeHtml(content)}</div>
        `;
        
        this.messagesContainer.appendChild(messageDiv);
        this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
    }
    
    setLoading(loading) {
        this.sendBtn.disabled = loading;
        this.messageInput.disabled = loading;
        
        if (loading) {
            const typingDiv = document.createElement('div');
            typingDiv.className = 'message bot';
            typingDiv.id = 'typing-indicator';
            typingDiv.innerHTML = `
                <div class="typing-indicator">
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                </div>
            `;
            this.messagesContainer.appendChild(typingDiv);
        } else {
            const typingIndicator = document.getElementById('typing-indicator');
            if (typingIndicator) typingIndicator.remove();
        }
        
        this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
    }
    
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
}

let chatApp;
document.addEventListener('DOMContentLoaded', () => {
    chatApp = new ChatApp();
});