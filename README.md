# Arch 64 | Advanced LangChain Chatbot 🚀

Arch 64 is a modern, premium AI chatbot platform powered by **Google Gemini 2.5** and built with **LangChain** and **FastAPI**. It features a glassmorphism-inspired web interface with real-time conversation history.

![Arch 64 chat bot Preview](app/static/image.png)

## ✨ Features

- **Advanced LLM**: Powered by Google's latest Gemini 2.5 Flash model.
- **Modern UI**: A premium, dark-mode web interface with smooth micro-animations.
- **Conversation Memory**: Context-aware chatting using LangChain's history management.
- **FastAPI Backend**: High-performance asynchronous API for zero-lag interactions.
- **Glassmorphism Design**: Minimalist and state-of-the-art aesthetics.

## 🛠️ Technology Stack

- **Backend**: Python, FastAPI, LangChain
- **Frontend**: HTML5, Vanilla CSS3, JavaScript (ES6+)
- **AI Engine**: Google Gemini 2.5
- **Environment**: Python-Dotenv

## 🚀 Getting Started

### 1. Prerequisites
Make sure you have Python 3.10+ installed.

### 2. Installation

Clone the repository and install the dependencies:

```powershell
pip install -r requirements.txt
cd app
pip install -r requirements.txt
```

### 3. Environment Setup

Create a `.env` file in the root directory and add your Google API key:

```env
GOOGLE_API_KEY=your_actual_api_key_here
```

### 4. Running the Application

Navigate to the `app` directory and start the server:

```powershell
cd app
python app.py
```

Open your browser and navigate to `http://localhost:8000` to start chatting!

## 📸 Project Structure

```text
├── app/
│   ├── static/          # Web frontend (HTML/CSS/JS/Images)
│   ├── app.py           # FastAPI Main application
│   ├── llm.py           # LLM configuration
│   ├── prompt.py        # Chat prompts & history logic
│   ├── requirements.txt # App-specific dependencies
│   └── ...
├── chatbot.py           # Terminal-based testing script
├── requirements.txt     # Global dependencies
└── README.md            # You are here!
```

---

*Rebranded and developed with ❤️ under the identity **Arch 64/Jinad Gamage***.
