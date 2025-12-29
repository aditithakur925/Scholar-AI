document.addEventListener("DOMContentLoaded", () => {
    const pdfFile = document.getElementById("pdfFile");
    const dropZone = document.getElementById("dropZone");
    const uploadBtn = document.getElementById("uploadBtn");
    const fileNameDisplay = document.getElementById("fileNameDisplay");
    const summaryBox = document.getElementById("summaryBox");
    const chatWindow = document.getElementById("chatWindow");
    const userInput = document.getElementById("userInput");
    const sendBtn = document.getElementById("sendBtn");
    const statusText = document.getElementById("statusText");
    const statusContainer = document.getElementById("statusContainer");

    /* ---------- Drag & Drop Logic ---------- */
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    dropZone.addEventListener('drop', (e) => {
        const files = e.dataTransfer.files;
        if (files.length) {
            pdfFile.files = files;
            fileNameDisplay.textContent = files[0].name;
        }
    });

    pdfFile.addEventListener("change", (e) => {
        if (e.target.files.length) {
            fileNameDisplay.textContent = e.target.files[0].name;
        }
    });

    /* ---------- UI State Management ---------- */
    function updateStatus(msg, type) {
        statusText.textContent = msg;
        statusContainer.className = `status-${type}`;
    }

    function addMessage(sender, text, type) {
        const msgHtml = `
            <div class="message ${type}">
                <div class="msg-bubble">${text}</div>
            </div>`;
        chatWindow.insertAdjacentHTML('beforeend', msgHtml);
        chatWindow.scrollTo({ top: chatWindow.scrollHeight, behavior: 'smooth' });
    }

    /* ---------- Functionality ---------- */
    uploadBtn.onclick = async () => {
        const file = pdfFile.files[0];
        if (!file) return alert("Please select or drop a PDF file first.");

        // Lock UI during processing
        updateStatus("Analyzing Paper...", "warning");
        uploadBtn.disabled = true;
        summaryBox.innerHTML = '<div class="text-muted">Extracting knowledge...</div>';

        const formData = new FormData();
        formData.append("file", file);

        try {
            const response = await fetch("/upload", {
                method: "POST",
                body: formData
            });

            if (!response.ok) throw new Error("Upload failed");

            const data = await response.json();

            // 1. Update Summary (Scrolling enabled via CSS)
            summaryBox.innerHTML = `<div class="fade-in">${data.summary}</div>`;
            
            // 2. Unlock Q&A Section
            updateStatus("Paper Ready", "success");
            userInput.disabled = false;
            sendBtn.disabled = false;
            userInput.placeholder = "Ask me anything about the paper...";
            
            addMessage("AI", "I've processed the document. You can now ask questions about its methodology, results, or data.", "system");

        } catch (err) {
            console.error(err);
            updateStatus("Error", "offline");
            summaryBox.innerHTML = '<div class="text-danger">Failed to analyze document.</div>';
        } finally {
            uploadBtn.disabled = false;
        }
    };

    async function handleAsk() {
        const question = userInput.value.trim();
        if (!question) return;

        addMessage("You", question, "user");
        userInput.value = "";
        
        // Show a temporary "Thinking" state
        updateStatus("Thinking...", "warning");

        try {
            const response = await fetch("/ask", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ question })
            });

            const data = await response.json();
            addMessage("AI", data.answer, "system");
            updateStatus("Paper Ready", "success");

        } catch (err) {
            addMessage("AI", "Sorry, I'm having trouble connecting to the brain.", "system");
            updateStatus("Error", "offline");
        }
    }

    sendBtn.onclick = handleAsk;
    userInput.onkeypress = (e) => {
        if (e.key === "Enter" && !userInput.disabled) handleAsk();
    };
    // --- Inside script.js ---

    const clearBtn = document.getElementById("clearChat");

    clearBtn.onclick = () => {
        if (confirm("Are you sure you want to clear the conversation?")) {
            // Clear all HTML inside the chat window
            chatWindow.innerHTML = "";
            
            // Optional: Re-add the initial system greeting
            addMessage("AI", "Chat cleared. I still remember the paper context—how can I help?", "system");
        }
    };
});
