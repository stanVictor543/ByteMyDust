const sendButton = document.querySelector('.send-button');

const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const chatContainer = document.getElementById('chat-container');

// --- NIEUW: Menu en Kleur instellingen ---
const menuToggleBtn = document.getElementById('menu-toggle');
const settingsDropdown = document.getElementById('settings-dropdown');
const bgColorPicker = document.getElementById('bg-color-picker');


// --- NIEUW: Check of er een opgeslagen kleur is bij het laden van de pagina ---
const savedColor = localStorage.getItem('chatBgColor');

if (savedColor) {
    // Pas de opgeslagen kleur toe op de achtergrond
    document.body.style.backgroundColor = savedColor;
    // Zorg dat de color picker in het menu ook de juiste kleur laat zien
    bgColorPicker.value = savedColor;
}

// Open/Sluit het dropdown menu
menuToggleBtn.addEventListener('click', function() {
    settingsDropdown.classList.toggle('show');
});

// Verander de achtergrondkleur zodra je een kleur kiest EN sla deze op
bgColorPicker.addEventListener('input', function(e) {
    const selectedColor = e.target.value;
    document.body.style.backgroundColor = selectedColor;
    
    // --- NIEUW: Sla de gekozen kleur op in de browser ---
    localStorage.setItem('chatBgColor', selectedColor);
});

// Sluit het menu als je ergens anders op het scherm klikt
document.addEventListener('click', function(e) {
    if (!menuToggleBtn.contains(e.target) && !settingsDropdown.contains(e.target)) {
        settingsDropdown.classList.remove('show');
    }
});
// --- EINDE NIEUW ---

const dummyResponse = "I don`t know the answer to this. Read the fk documents.";

userInput.addEventListener('keydown', function(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        chatForm.dispatchEvent(new Event('submit'));
    }
});

chatForm.addEventListener('submit', function(e) {
    e.preventDefault();
    
    const messageText = userInput.value.trim();
    if (!messageText) return;

    // Verwijder de startscherm layout bij de eerste vraag
    if (document.body.classList.contains('start-screen')) {
        document.body.classList.remove('start-screen');
    }

    // Voeg het bericht toe (dit stond er twee keer in, nu nog maar één keer!)
    appendMessage(messageText, 'user');
    
    // Maak het veld leeg en pas de hoogte aan
    userInput.value = '';
    userInput.style.height = 'auto';

    // Schakel input en knop uit
    userInput.disabled = true;
    sendButton.disabled = true;
    userInput.placeholder = "Waiting for response...";

    // Simuleer de wachttijd van de bot
    setTimeout(() => {
        appendMessage(dummyResponse, 'bot');
        
        userInput.disabled = false;
        sendButton.disabled = false;
        userInput.placeholder = "Ask a question...";
        userInput.focus();
    }, 1000);
});

function appendMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message', sender);
    
    const contentDiv = document.createElement('div');
    contentDiv.classList.add('message-content');
    contentDiv.textContent = text;
    
    messageDiv.appendChild(contentDiv);
    chatContainer.appendChild(messageDiv);
    
    chatContainer.scrollTop = chatContainer.scrollHeight;
}