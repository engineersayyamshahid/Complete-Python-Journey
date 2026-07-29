# 🤖 AI WhatsApp Auto Reply Bot (Python)

An AI-powered WhatsApp automation bot built with Python. The bot automatically reads the latest chat messages from WhatsApp Web, analyzes the conversation using Google's Gemini AI, generates a context-aware reply, and sends the response automatically.

> **Note:** This project is intended for educational purposes and learning Python automation, AI integration, and desktop scripting.

---

# 🚀 Features

* 💬 Reads WhatsApp chat messages automatically
* 📋 Copies chat history using the clipboard
* 🤖 Generates AI-powered replies with Google Gemini
* ⌨️ Automatically pastes and sends responses
* 🖱️ Desktop automation using mouse and keyboard control
* ⚡ Fast and lightweight implementation

---

# 📚 Technologies Used

* Python 3
* PyAutoGUI
* Pyperclip
* Google Gemini API
* Time Module

---

# 📂 Project Structure

```text
WhatsApp-AI-Bot/
│
├── bot.py
├── requirements.txt
└── README.md
```

---

# ⚙️ How It Works

1. Waits a few seconds for you to open **WhatsApp Web**.
2. Clicks on the WhatsApp window.
3. Selects the current chat history.
4. Copies the messages to the clipboard.
5. Sends the conversation to **Google Gemini AI**.
6. Generates a context-aware reply.
7. Copies the AI response.
8. Pastes it into the message box.
9. Sends the message automatically.

---

# 📦 Required Libraries

Install the required packages:

```bash
pip install pyautogui
pip install pyperclip
pip install google-genai
```

Or install everything at once:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

```bash
python bot.py
```

---

# 🎯 Concepts Used

* Desktop Automation
* Mouse Automation
* Keyboard Automation
* Clipboard Management
* AI API Integration
* Prompt Engineering
* Chat Context Processing
* Python Modules

---

# 💡 Learning Outcomes

By building this project, you will learn:

* Automating desktop applications with PyAutoGUI.
* Reading and writing clipboard data using Pyperclip.
* Integrating Google Gemini AI into Python applications.
* Creating context-aware AI responses.
* Automating repetitive messaging workflows.

---

# 🔧 Future Improvements

* Detect new messages automatically
* Support multiple chats
* Add a graphical user interface (GUI)
* Make screen coordinates dynamic
* Use OCR instead of fixed mouse positions
* Support multiple AI models
* Add logging and conversation history
* Voice input and speech responses

---

# ⚠️ Important Notes

* This project relies on **screen coordinates**, so it may need adjustments for different screen sizes and display resolutions.
* Keep your Google Gemini API key secure. Store it in a `.env` file or environment variables instead of hardcoding it into the source code.
* Use this project responsibly and in accordance with the terms of service of the platforms you automate.

---

## 👨‍💻 Author

**Engineer Sayyam Shahid**

* Python Developer
* AI & Machine Learning Enthusiast
* Full Stack MERN Developer

Happy Coding! 🚀🐍
