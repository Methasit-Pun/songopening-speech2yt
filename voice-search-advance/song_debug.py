import speech_recognition as sr
import pyttsx3
import subprocess
from yt_dlp import YoutubeDL
import re
import webbrowser


# 🎤 Speak via TTS
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# 🔍 Use yt-dlp to search YouTube and return the first video URL
def search_youtube(query):
    print(f"🔎 Searching YouTube for: {query}")
    ydl_opts = {
        'quiet': True,
        'format': 'bestaudio/best',
        'default_search': 'ytsearch1',  # top result
        'noplaylist': True,
        'extract_flat': False,
    }

    with YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(query, download=False)
            if 'entries' in info:
                video_url = info['entries'][0]['webpage_url']
            else:
                video_url = info['webpage_url']
            print("🎵 URL found:", video_url)
            return video_url
        except Exception as e:
            print("❌ YouTube search error:", e)
            return None

# ▶️ Use ffplay to play the song (streamed, not downloaded)
# def play_audio_from_url(url):
#     print("▶️ Playing audio...")
#     subprocess.run(['ffplay', '-nodisp', '-autoexit', url], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)

def play_audio_from_url(url):
    print("🌐 Opening in browser:", url)
    webbrowser.open(url)  # Opens YouTube video in browser


# 🧠 Extract the meaningful part of the command (e.g. remove "Hey Tokky")
def parse_command(full_text):
    text = full_text.lower()
    # Remove variations of 'hey tokky' trigger
    trigger_pattern = r"(เฮ้|เปิดเพลง|เล่นเพลง|hey)?\s*(ท้อกกี้|tokky|tokki|ทอกกี้|ท๊อกกี้)?\s*"
    cleaned_text = re.sub(trigger_pattern, "", text).strip()
    print("🧠 Parsed query:", cleaned_text)
    return cleaned_text

# 🔁 Main loop that listens for commands
def listen_for_tokky():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    print("🎤 Waiting for 'Hey Tokky'...")

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        while True:
            try:
                print("👂 Listening...")
                audio = recognizer.listen(source)
                command = recognizer.recognize_google(audio, language="th-TH").lower()

                print("🗣️ Heard:", command)

                # If Tokky was called
                if "tokky" in command or "coffee" in command or "talk" in command or "กี้" in command or "shopee" in command or "เปิด" in command:
                    speak("ได้เลย กำลังหาเพลงให้")
                    query = parse_command(command)
                    if len(query) < 2:
                        speak("พูดชื่อเพลงอีกครั้งนะครับ")
                        continue
                    url = search_youtube(query)
                    if url:
                        play_audio_from_url(url)
                    else:
                        speak("ขอโทษครับ หาเพลงไม่เจอ")
            except sr.UnknownValueError:
                print("❌ ไม่เข้าใจคำพูด")
            except sr.RequestError as e:
                print("🔌 Network error:", e)

if __name__ == "__main__":
    listen_for_tokky()
    


