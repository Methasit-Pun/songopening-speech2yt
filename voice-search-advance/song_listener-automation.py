import speech_recognition as sr
import pyttsx3
import subprocess
from yt_dlp import YoutubeDL

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def search_youtube(query):
    print(f"🔎 Searching YouTube for: {query}")
    ydl_opts = {
        'quiet': True,
        'format': 'bestaudio/best',
        'default_search': 'ytsearch1',
        'noplaylist': True,
        'extract_flat': 'in_playlist',
    }

    with YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(query, download=False)
            video_url = info['entries'][0]['url'] if 'entries' in info else info['url']
            print("🎵 Found URL:", video_url)
            return f"https://www.youtube.com/watch?v={video_url}" if "youtube.com" not in video_url else video_url
        except Exception as e:
            print("❌ Error searching YouTube:", e)
            return None

def play_audio_from_url(url):
    print("▶️ Playing:", url)
    # You can use either ffplay or mpv, uncomment one
    subprocess.run(['ffplay', '-nodisp', '-autoexit', url])
    # subprocess.run(['mpv', '--no-video', url])

def parse_command(text):
    keywords = ["tokky", "ท้อกกี้", "ทอกกี้", "ท๊อกกี้", "tokki", "ท๊อกกิ"]
    for key in keywords:
        if key in text.lower():
            return text.lower().replace(key, "").strip()
    return text

def listen_for_tokky():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    print("🎤 Waiting for 'Hey Tokky'...")

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        while True:
            try:
                print("Listening...")
                audio = recognizer.listen(source)
                command = recognizer.recognize_google(audio, language="th-TH").lower()

                print("Heard:", command)

                if "tokky" in command or "ท้อกกี้" in command:
                    speak("ได้เลย กำลังเปิดเพลงให้")
                    song_request = parse_command(command)
                    print("🎙️ Request:", song_request)
                    url = search_youtube(song_request)
                    if url:
                        play_audio_from_url(url)
                    else:
                        speak("หาเพลงไม่เจอ ลองใหม่อีกครั้งนะ")
            except sr.UnknownValueError:
                print("❌ ไม่เข้าใจคำพูด")
            except sr.RequestError as e:
                print("🔌 Error:", e)

if __name__ == "__main__":
    listen_for_tokky()
