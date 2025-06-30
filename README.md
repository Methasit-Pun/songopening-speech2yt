# 🎤 Voice Search Song Opener: Speech2YT Automation

A hands-free voice-controlled system that listens to a spoken song name and automatically opens it on YouTube — perfect for shared spaces like coworking rooms, cafés, or events.

Built with a modern Next.js + Tailwind web interface and a Python-powered speech-to-text engine, running seamlessly on Raspberry Pi.

---

## 🧠 Key Features

- 🗣️ **Voice-Activated Search**  
  Use natural speech to search for your favorite songs.

- 🎬 **Automatic YouTube Playback**  
  Instantly opens the top YouTube result in a browser.

- 🖥️ **Web Interface**  
  A beautiful Next.js + Tailwind dashboard for controlling and configuring the Raspberry Pi system.

- 🍓 **Runs on Raspberry Pi**  
  Lightweight and reliable for kiosks, shared spaces, or smart office/music corners.

---

## 📦 Tech Stack

| Layer        | Tech                             |
|--------------|----------------------------------|
| Frontend     | Next.js, TailwindCSS             |
| Backend      | Python, Flask (optional for API) |
| Audio Input  | `speech_recognition`, `pyttsx3`  |
| YouTube      | `yt_dlp`, `subprocess`           |
| Platform     | Raspberry Pi OS                  |

---

## 🖼️ Architecture

```

🎤 Voice Input
↓
🧠 Python Speech-to-Text (speech\_recognition)
↓
🔍 YouTube Search (yt\_dlp)
↓
🌐 Open YouTube in Browser (subprocess)
↓
🎵 Music Starts Playing

````

---

## 🚀 Getting Started

### 🔧 Prerequisites

- Raspberry Pi with microphone input
- Python 3.7+
- Node.js 18+
- Chrome or Chromium installed

---

### 🐍 Python Setup (Backend)

```bash
# Clone the repo
git clone https://github.com/Methasit-Pun/songopening-speech2yt.git
cd songopening-speech2yt

# Install dependencies
pip install speechrecognition pyttsx3 yt_dlp

# Run the Python script
python main.py
````

```python
# main.py (simplified)
import speech_recognition as sr
import pyttsx3
import subprocess
from yt_dlp import YoutubeDL

# Capture speech
# Convert to text
# Search song
# Open in browser
```

---

### 🌐 Web Interface Setup (Frontend)

```bash
# In the main project folder
cd web-frontend

# Install dependencies
npm install

# Run the dev server
npm run dev
```

Then visit [http://localhost:3000](http://localhost:3000)

---

## 🧪 Use Case: Coworking Space DJ Assistant

This system is installed in our coworking space to let anyone:

1. Say the name of a song (e.g., "Play 'Blinding Lights'")
2. System recognizes the voice
3. Automatically opens the song in the browser and plays it
4. All with zero clicks 🎉

---

## 📍 Future Improvements

* [ ] Play audio directly (instead of opening YouTube)
* [ ] Add language selection and multi-user voice profiles
* [ ] Integrate with Spotify or YouTube API for better accuracy
* [ ] Voice command from web interface

---

## 🤝 Contribution

Pull requests are welcome! Feel free to fork and enhance the voice DJ system.

---

## 📄 License

MIT License — free for personal or commercial use with credit.

---

## 🙌 Credits

Built with ❤️ by Methasit Boonpun and the team at Chulalongkorn Engineering.
Inspired by real-world needs to make shared spaces more interactive and fun!


