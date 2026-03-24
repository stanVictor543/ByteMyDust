const sendButton = document.querySelector('.send-button');
const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const chatContainer = document.getElementById('chat-container');

// --- Menu & colour settings ---
const menuToggleBtn = document.getElementById('menu-toggle');
const settingsDropdown = document.getElementById('settings-dropdown');
const bgColorPicker = document.getElementById('bg-color-picker');

const savedColor = localStorage.getItem('chatBgColor');
if (savedColor) {
    document.body.style.backgroundColor = savedColor;
    bgColorPicker.value = savedColor;
}

menuToggleBtn.addEventListener('click', function () {
    settingsDropdown.classList.toggle('show');
});

bgColorPicker.addEventListener('input', function (e) {
    const selectedColor = e.target.value;
    document.body.style.backgroundColor = selectedColor;
    localStorage.setItem('chatBgColor', selectedColor);
});

document.addEventListener('click', function (e) {
    if (!menuToggleBtn.contains(e.target) && !settingsDropdown.contains(e.target)) {
        settingsDropdown.classList.remove('show');
    }
});

// --- Chat logic ---

// Point this at your FastAPI server.
// During local dev the backend runs on port 8000, frontend on its own server.
const API_URL = 'http://localhost:8050/api/chat';

userInput.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        chatForm.dispatchEvent(new Event('submit'));
    }
});

chatForm.addEventListener('submit', async function (e) {
    e.preventDefault();
    const messageText = userInput.value.trim();
    if (!messageText) return;

    // Remove start-screen layout on first message
    if (document.body.classList.contains('start-screen')) {
        document.body.classList.remove('start-screen');
    }

    appendMessage(messageText, 'user');

    userInput.value = '';
    userInput.style.height = 'auto';
    userInput.disabled = true;
    sendButton.disabled = true;
    userInput.placeholder = 'Waiting for response...';

    // Show a typing indicator while waiting
    const typingId = appendTypingIndicator();

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ question: messageText }),
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();
        removeTypingIndicator(typingId);
        appendMessage(data.answer, 'bot');

    } catch (err) {
        console.error('Error calling backend:', err);
        removeTypingIndicator(typingId);
        appendMessage('Something went wrong. Please try again later.', 'bot');
    } finally {
        userInput.disabled = false;
        sendButton.disabled = false;
        userInput.placeholder = 'Ask a question...';
        userInput.focus();
    }
});

function appendMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message', sender);
    const contentDiv = document.createElement('div');
    contentDiv.classList.add('message-content');
    // Als de bot praat, zet de Markdown om naar mooie HTML.
    // Voor de gebruiker houden we het gewone tekst (dat is veiliger).
    if (sender === 'bot') {
        contentDiv.innerHTML = marked.parse(text);
    } else {
        contentDiv.textContent = text;
    }
    
    messageDiv.appendChild(contentDiv);
    chatContainer.appendChild(messageDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

function appendTypingIndicator() {
    const id = 'typing-' + Date.now();
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message', 'bot');
    messageDiv.id = id;
    const contentDiv = document.createElement('div');
    contentDiv.classList.add('message-content');
    contentDiv.textContent = '…';
    messageDiv.appendChild(contentDiv);
    chatContainer.appendChild(messageDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    return id;
}

function removeTypingIndicator(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}