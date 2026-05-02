print("App starting...")
from flask import Flask, render_template_string, request, jsonify
import random

app = Flask(__name__)

# 💬 LNCT DATA
college_data = {
    "hi": [
        "Hey! 😊 I’m your LNCT Assistant. Ask me about courses, fees, hostels, campus, placements, safety, or facilities."
    ],

    "courses": ["""
📚 <b>Courses Offered</b><br><br>

🎓 B.Tech (CSE, AI, AIML, AIDS, ECE, ME, CE)<br>
💼 MBA<br>
💻 MCA<br>
🧑‍💻 BCA<br>
🎓 BBA<br>
"""],

    "fees": ["""
💰 <b>Fees Structure</b><br><br>

🎓 B.Tech: ₹1.0L – ₹1.37L/year<br>
💼 MBA: ₹80k – ₹1.38L total<br>
💻 MCA: ~₹1.31L total<br>
🧑‍💻 BCA: ~₹1.5L total<br>
"""],

    "hostel": ["""
🏠 <b>Hostels at LNCT</b><br><br>

👦 <b>Boys Hostels:</b><br>
• Ratanpur Boys Hostel<br>
• Tripuri Hostel<br>
• Kalyani Boys Hostel<br>
• Raipur Boys Hostel<br><br>

👧 <b>Girls Hostels:</b><br>
• Sarayupara Girls Hostel<br>
• Mahishmati Girls Hostel<br><br>

📍 All hostels are inside LNCT campus (Raisen Road, Bhopal)<br><br>

✔ Mess food<br>
✔ WiFi<br>
✔ CCTV security<br>
✔ 24/7 guards<br>
"""],

    "campus": ["""
🏫 <b>Campus Buildings</b><br><br>

🏢 Main E Block – Core academic block<br>
🏢 New S Block – Modern classrooms<br>
🏢 Old S Block – Traditional classrooms<br>
🏢 Vishwakarma Block – Engineering labs/workshops<br>
🏢 Pharmacy Building – Pharmacy department<br>
🏢 CV Raman Block – Science & research labs<br><br>

📌 LNCT has multiple academic blocks for different departments.
"""],

    "placements": ["""
💼 <b>Placements</b><br><br>

🏢 Companies: TCS, Infosys, Wipro, Capgemini, Cognizant<br>
📊 Average: 3–6 LPA<br>
🚀 Highest: 10–20+ LPA<br><br>

📌 CSE branch gets the best placements
"""],

    "safety": ["""
🔒 <b>Safety</b><br><br>

✔ 24/7 security<br>
✔ CCTV cameras<br>
✔ Anti-ragging strict rules<br>
✔ Separate hostels<br>
"""],

    "facilities": ["""
🏫 <b>Facilities</b><br><br>

📚 Library<br>
💻 Labs<br>
🏀 Sports grounds<br>
🍽️ Cafeteria<br>
🏋️ Gym<br>
📶 WiFi campus<br>
"""],

    "location": ["""
📍 <b>Location</b><br><br>

LNCT is located on Raisen Road, Bhopal (Madhya Pradesh)<br>
Well connected with city transport 🚉
"""]
}

fallback = [
    "I didn’t understand 🤔 Try: courses, fees, hostel, campus, placements 🙂",
    "Hmm not sure about that. Ask something about LNCT 👍"
]

# ---------------- UI ----------------
@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>LNCT Assistant</title>

<style>
body {
    margin: 0;
    height: 100vh;
    font-family: Arial;
    background: url("{{ url_for('static', filename='bg.jpg') }}") no-repeat center center/cover;
}

/* overlay */
body::before {
    content: "";
    position: fixed;
    width: 100%;
    height: 100%;
    background: rgba(0,0,0,0.55);
    z-index: 0;
}

/* chat box */
.chat-container {
    position: relative;
    width: 90%;
    max-width: 780px;
    height: 85vh;
    margin: auto;
    top: 50%;
    transform: translateY(-50%);
    background: rgba(255,255,255,0.12);
    backdrop-filter: blur(25px);
    border-radius: 25px;
    display: flex;
    flex-direction: column;
    z-index: 1;
    overflow: hidden;
    box-shadow: 0 10px 40px rgba(0,0,0,0.5);
}

/* header */
.chat-header {
    color: white;
    text-align: center;
    padding: 18px;
    font-size: 22px;
    font-weight: bold;
    background: rgba(10,31,68,0.75);
}

/* chat area */
.chat-box {
    flex: 1;
    padding: 15px;
    overflow-y: auto;
}

/* messages */
.message {
    padding: 12px;
    margin: 8px;
    border-radius: 15px;
    max-width: 75%;
    line-height: 1.5;
    animation: fadeIn 0.2s ease;
}

.user {
    background: #0a1f44;
    color: white;
    margin-left: auto;
}

.bot {
    background: white;
    color: black;
}

/* input */
.chat-input {
    display: flex;
    padding: 12px;
    background: rgba(255,255,255,0.1);
}

.chat-input input {
    flex: 1;
    padding: 12px;
    border-radius: 25px;
    border: none;
    outline: none;
}

.chat-input button {
    margin-left: 10px;
    padding: 12px 18px;
    border-radius: 25px;
    background: #0a1f44;
    color: white;
    border: none;
    cursor: pointer;
}

/* 🔥 TYPING BUBBLES (FIXED PROPERLY) */
.typing {
    display: flex;
    gap: 6px;
    padding: 6px;
}

.typing span {
    width: 8px;
    height: 8px;
    background: #666;
    border-radius: 50%;
    animation: bounce 1s infinite;
}

.typing span:nth-child(2){animation-delay:0.2s;}
.typing span:nth-child(3){animation-delay:0.4s;}

@keyframes bounce {
    0%,80%,100%{transform:scale(0);}
    40%{transform:scale(1);}
}

/* fade */
@keyframes fadeIn {
    from {opacity:0; transform:translateY(5px);}
    to {opacity:1; transform:translateY(0);}
}
</style>
</head>

<body>

<div class="chat-container">

<div class="chat-header">🎓 LNCT Virtual Assistant</div>

<div id="chat" class="chat-box"></div>

<div class="chat-input">
    <input id="userInput" placeholder="Ask about LNCT...">
    <button onclick="sendMessage()">Send</button>
</div>

</div>

<script>

let chat = document.getElementById("chat");

// 👋 welcome message
window.onload = function(){
    chat.innerHTML += "<div class='message bot'>👋 Hi! Ask me anything about LNCT.</div>";
};

// 📤 send message
function sendMessage(){
    let inputField = document.getElementById("userInput");
    let input = inputField.value.trim();
    if(input === "") return;

    chat.innerHTML += `<div class="message user">${input}</div>`;

    // 🟡 typing bubble (IMPORTANT FIX)
    let typing = document.createElement("div");
    typing.className = "message bot";
    typing.innerHTML = `
        <div class="typing">
            <span></span><span></span><span></span>
        </div>
    `;

    chat.appendChild(typing);
    chat.scrollTop = chat.scrollHeight;

    fetch("/get", {
        method:"POST",
        body: JSON.stringify({message: input}),
        headers: {"Content-Type":"application/json"}
    })
    .then(res => res.json())
    .then(data => {
        typing.remove();
        chat.innerHTML += `<div class="message bot">${data.reply}</div>`;
        chat.scrollTop = chat.scrollHeight;
    });

    inputField.value = "";
}

// ⌨️ ENTER KEY SUPPORT
document.getElementById("userInput").addEventListener("keydown", function(e){
    if(e.key === "Enter"){
        sendMessage();
    }
});

</script>

</body>
</html>
""")


@app.route("/get", methods=["POST"])
def bot():
    msg = request.json["message"].lower()

    for key in college_data:
        if key in msg:
            return jsonify({"reply": random.choice(college_data[key])})

    return jsonify({"reply": random.choice(fallback)})


if __name__ == "__main__":
    import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

