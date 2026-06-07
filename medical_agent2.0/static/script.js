console.log("JS Loaded");

document.getElementById("sendBtn").addEventListener("click", () => {
    console.log("SEND BUTTON CLICKED");
});


// ==========================
// DOM ELEMENTS
// ==========================

const sendBtn = document.getElementById("sendBtn");
const msgInput = document.getElementById("msgInput");
const msgList = document.getElementById("msgList");
const messages = document.getElementById("messages");


// ==========================
// USER INFO
// ==========================

const email = localStorage.getItem("userEmail");

if (email) {
    const userEmail = document.getElementById("userEmail");
    const userName = document.getElementById("userName");

    if (userEmail) userEmail.innerText = email;
    if (userName) userName.innerText = email.split("@")[0];
}


// ==========================
// SEND MESSAGE
// ==========================

async function sendMessage() {

    const text = msgInput.value.trim();

    if (!text) return;

    // User Message
    msgList.innerHTML += `
        <div class="user-message">
            ${text}
        </div>
    `;

    msgInput.value = "";

    scrollToBottom();

    // Typing Message
    const typingDiv = document.createElement("div");
    typingDiv.className = "ai-message";
    typingDiv.id = "typing";

    typingDiv.innerHTML = `
        Thinking...
    `;

    msgList.appendChild(typingDiv);

    scrollToBottom();

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: text
            })
        });

        const data = await response.json();

        // Remove typing
        document.getElementById("typing")?.remove();

        msgList.innerHTML += `
            <div class="ai-message">
                ${data.reply}
            </div>
        `;

        scrollToBottom();

    } catch (error) {

        document.getElementById("typing")?.remove();

        msgList.innerHTML += `
            <div class="ai-message">
                Could not connect to server.
            </div>
        `;

        scrollToBottom();

        console.error(error);
    }
}


// ==========================
// SCROLL
// ==========================

function scrollToBottom() {

    if (messages) {
        messages.scrollTop = messages.scrollHeight;
    }
}


// ==========================
// BUTTON CLICK
// ==========================

if (sendBtn) {
    sendBtn.addEventListener("click", sendMessage);
}


// ==========================
// ENTER KEY
// ==========================

if (msgInput) {

    msgInput.addEventListener("keydown", function (e) {

        if (e.key === "Enter" && !e.shiftKey) {

            e.preventDefault();

            sendMessage();
        }
    });
}


// ==========================
// NEW CHAT BUTTON
// ==========================

const newChatBtn = document.querySelector(".new-chat-btn");

if (newChatBtn) {

    newChatBtn.addEventListener("click", () => {

        msgList.innerHTML = "";

        if (msgInput) {
            msgInput.value = "";
        }
    });
}

console.log("MediAssist JS Loaded Successfully");

window.addEventListener("load", () => {
    addToHistory("New Chat 1");
});

document.getElementById("homeBtn").onclick = () => {
    alert("Home clicked");
};

document.getElementById("chatBtn").onclick = () => {
    alert("Chats clicked");
};

document.getElementById("reportBtn").onclick = () => {
    alert("Reports clicked");
};

document.getElementById("trackerBtn").onclick = () => {
    alert("Health Tracker clicked");
};

document.getElementById("settingsBtn").onclick = () => {
    alert("Settings clicked");
};