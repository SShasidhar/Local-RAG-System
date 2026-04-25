const fileUpload = document.getElementById('file-upload');
const uploadBtn = document.getElementById('upload-btn');
const uploadStatus = document.getElementById('upload-status');

const chatMessages = document.getElementById('chat-messages');
const chatInput = document.getElementById('chat-input');
const sendBtn = document.getElementById('send-btn');

// --- UPLOAD LOGIC ---
uploadBtn.addEventListener('click', async () => {
    const files = fileUpload.files;
    if (files.length === 0) {
        showStatus('Please select files first.', '#ef4444');
        return;
    }

    uploadBtn.disabled = true;
    uploadBtn.textContent = 'Uploading...';

    // Upload each file
    let successCount = 0;
    for (let i = 0; i < files.length; i++) {
        const formData = new FormData();
        formData.append('file', files[i]);

        try {
            const res = await fetch('/api/upload', {
                method: 'POST',
                body: formData
            });
            if (res.ok) {
                successCount++;
            } else {
                const errData = await res.json();
                console.error("Server API Error:", errData);
                showStatus(`Failed: ${errData.detail}`, '#ef4444');
                return; // Stop uploading any remaining files and show error
            }
        } catch (e) {
            console.error("Network Upload error", e);
            showStatus('Network error during upload.', '#ef4444');
            return;
        }
    }

    uploadBtn.disabled = false;
    uploadBtn.textContent = 'Upload to Brain';

    // Evaluate against the static original count because clearing value resets files.length to 0
    const totalFiles = files.length;
    fileUpload.value = '';

    if (successCount === totalFiles) {
        showStatus(`Success! Embedded ${successCount} file(s).`, '#10b981');
    } else {
        showStatus(`Finished with errors. Only ${successCount}/${totalFiles} succeeded.`, '#f59e0b');
    }
});

function showStatus(text, color) {
    uploadStatus.style.display = 'block';
    uploadStatus.textContent = text;
    uploadStatus.style.backgroundColor = color + '33'; // transparent background
    uploadStatus.style.color = color;
    uploadStatus.style.border = `1px solid ${color}66`;
    setTimeout(() => { uploadStatus.style.display = 'none'; }, 5000);
}

// --- CHAT LOGIC ---
function addMessage(text, type) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${type}`;
    msgDiv.textContent = text;
    chatMessages.appendChild(msgDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendMessage() {
    const query = chatInput.value.trim();
    if (!query) return;

    addMessage(query, 'user');
    chatInput.value = '';

    const botMsgDiv = document.createElement('div');
    botMsgDiv.className = 'message bot';
    botMsgDiv.textContent = 'Thinking...';
    chatMessages.appendChild(botMsgDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query })
        });

        const data = await response.json();
        if (response.ok) {
            botMsgDiv.textContent = data.answer;
        } else {
            botMsgDiv.textContent = `Error: ${data.detail}`;
            botMsgDiv.style.color = '#ef4444';
        }
    } catch (err) {
        botMsgDiv.textContent = `Network Error.`;
        botMsgDiv.style.color = '#ef4444';
    }
}

sendBtn.addEventListener('click', sendMessage);
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendMessage();
});
