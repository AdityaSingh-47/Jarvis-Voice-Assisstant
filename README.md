# 🤖 Jarvis - Python Voice Assistant

Jarvis is a beginner-friendly Python voice assistant inspired by virtual assistants like Alexa and Google Assistant.

It listens for the wake word **"Jarvis"**, understands voice commands, performs simple tasks, and uses the OpenAI API to answer general questions.

## ✨ Features

- 🎙️ **Voice Recognition:** Recognizes voice commands using SpeechRecognition.
- 🔊 **Text-to-Speech:** Responds using pyttsx3.
- 🌐 **Open Websites:** Opens Google, YouTube, and LinkedIn through voice commands.
- 🎵 **Play Music:** Plays selected songs using voice commands.
- 📰 **Latest News:** Fetches top headlines using NewsAPI.
- 🧠 **AI-Powered Responses:** Uses the OpenAI API to answer general questions.

## 🛠️ Technologies Used

- Python
- OpenAI API
- SpeechRecognition
- PyAudio
- pyttsx3
- Requests
- Webbrowser

## 📁 Project Structure

```text
Jarvis-AI/
│
├── .venv/
├── main.py
├── client.py
├── musicLibrary.py
├── requirements.txt
├── .gitignore
└── README.md
```

> The `.venv` folder is created locally and should not be uploaded to GitHub.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Jarvis-AI-Assistant.git
```

### 2. Navigate to the project folder

```bash
cd Jarvis-AI-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Configuration

Jarvis uses two APIs:

1. **OpenAI API** – For AI-powered answers.
2. **NewsAPI** – For fetching news headlines.

You need API keys to use these features.

Set your API keys as environment variables in PowerShell:

```powershell
$env:OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
$env:NEWS_API_KEY="YOUR_NEWS_API_KEY"
```

Make sure your Python code reads these environment variables. Never upload API keys or `.env` files to GitHub.

## ▶️ Run the Project

Start Jarvis using:

```bash
python main.py
```

Wait for Jarvis to initialize, then say:

**"Jarvis"**

After it activates, give it a command.

## 💬 Example Voice Commands

| Voice Command | Action |
|---|---|
| "Open Google" | Opens Google |
| "Open YouTube" | Opens YouTube |
| "Open LinkedIn" | Opens LinkedIn |
| "Play Luxury" | Plays a selected song |
| "Tell me the news" | Reads news headlines |
| "Who is Salman Khan?" | Gets an AI-generated answer |

## 🎯 Learning Outcomes

Through this project, I learned:

- Python functions and modules.
- Working with external Python libraries.
- Voice recognition and text-to-speech.
- Making API requests.
- Working with JSON responses.
- Integrating an AI API into a Python application.
- Using virtual environments and Git.

## 🚀 Future Improvements

- Add more voice commands.
- Improve natural language understanding.
- Add weather information.
- Add a graphical user interface.
- Improve error handling and conversation flow.

## 👨‍💻 Author

Built as a beginner Python and AI project to explore voice assistants and API integration.

