# 🤖 Jarvis AI Voice Assistant (Python)

A smart AI-powered voice assistant built with Python that listens for the wake word **"Jarvis"**, understands voice commands, opens websites, plays music, reads the latest news, and answers general questions using Google's Gemini AI.

---

# 🚀 Features

* 🎤 Wake Word Detection ("Jarvis")
* 🗣️ Voice Recognition
* 🔊 Text-to-Speech Response
* 🤖 AI-Powered Conversations (Google Gemini)
* 🌐 Open Popular Websites
* 🎵 Play Music from a Custom Library
* 📰 Read the Latest News
* ⚡ Fast Voice Command Processing
* 🖥️ Simple and Easy-to-Understand Python Code

---

# 📚 Technologies Used

* Python 3
* SpeechRecognition
* Google Gemini API
* gTTS (Google Text-to-Speech)
* pygame
* pyttsx3
* requests
* webbrowser

---

# 📂 Project Structure

```text
Jarvis-AI/
│
├── Jarvis.py
├── musicLibaray.py
├── temp.mp3
├── README.md
└── requirements.txt
```

---

# 🎯 Features Explained

## 🎤 Voice Recognition

The assistant continuously listens through your microphone and waits for the wake word:

```text
Jarvis
```

After hearing the wake word, it activates and listens for your command.

---

## 🤖 AI Chat

If the command is not predefined, Jarvis sends it to **Google Gemini AI**, which generates a short and intelligent response.

Examples:

* What is Python?
* Explain Machine Learning.
* Who is Elon Musk?
* Tell me a joke.

---

## 🌍 Open Websites

Jarvis can instantly open popular websites, including:

* Google
* YouTube
* GitHub
* LinkedIn
* Facebook
* TikTok
* WhatsApp Web

Example Commands:

```text
Open Google
Open YouTube
Open GitHub
```

---

## 🎵 Music Player

Jarvis can play songs stored inside your `musicLibaray.py` file.

Example:

```text
Play Believer
Play Shape of You
Play Faded
```

---

## 📰 News Reader

Jarvis uses the **NewsAPI** to fetch and read the latest headlines.

Example:

```text
News
Tell me today's news
```

---

## 🔊 Text-to-Speech

Responses are converted into natural speech using **Google Text-to-Speech (gTTS)** and played using **pygame**.

---

# 🛠️ Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/Jarvis-AI.git

cd Jarvis-AI
```

---

## Install Required Libraries

```bash
pip install speechrecognition

pip install pyttsx3

pip install pygame

pip install gtts

pip install requests

pip install google-genai

pip install pyaudio
```

Or install everything at once:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

```bash
python Jarvis.py
```

---

# 📦 Required Python Modules

* SpeechRecognition
* pyttsx3
* pygame
* gTTS
* requests
* google-genai
* webbrowser
* os

---

# 🔑 API Keys

This project requires:

* Google Gemini API Key
* NewsAPI Key

Store your API keys securely using environment variables or a `.env` file instead of hardcoding them in your source code.

---

# 💡 Example Commands

```text
Jarvis

Open Google

Open YouTube

Open GitHub

Play Believer

News

What is Artificial Intelligence?

Tell me about Python

Who invented computers?
```

---

# 🎯 Learning Outcomes

By building this project, you will learn:

* Voice Recognition in Python
* Text-to-Speech
* Google Gemini AI Integration
* REST API Integration
* NewsAPI Usage
* Working with Audio Files
* Python Modules
* Web Automation
* Real-Time Voice Processing
* Building AI Voice Assistants

---

# 🚀 Future Improvements

* Weather Updates
* Desktop Application Control
* WhatsApp Message Automation
* Email Sending
* Reminder & Alarm System
* Calculator
* File Search
* Open Installed Applications
* Smart Home Integration
* Chat History
* GUI using Tkinter or PyQt
* Multi-language Support

---

# 📄 License

This project is created for learning and educational purposes. Feel free to modify and improve it.

---

## 👨‍💻 Author

**Engineer Sayyam Shahid**

* Python Developer
* AI & Machine Learning Enthusiast
* Full Stack MERN Developer

⭐ If you found this project helpful, don't forget to **Star** the repository!
