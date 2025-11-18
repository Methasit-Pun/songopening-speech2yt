import speech_recognition as sr
import pyttsx3
import subprocess
from yt_dlp import YoutubeDL
import re
import webbrowser
from difflib import get_close_matches

# 🎵 Approved song list - only these songs can be played
APPROVED_SONGS = [
    "Symphony No.5 I – Beethoven",
    "Tristesse Etude – Chopin",
    "O mio babbino caro – Puccini",
    "O Sole Mio – di Capua",
    "Honey Pie – The Beatles",
    "Symphony No.9 IV – Beethoven",
    "Eine kleine Nachtmusik I – Mozart",
    "Radetzky March – Strauss I",
    "Lute Concerto I – Vivaldi",
    "Symphony No.5 IV – Beethoven",
    "Canon in D – Pachelbel",
    "Spring I – Vivaldi",
    "Winter I – Vivaldi",
    "Toccata and Fugue – Bach",
    "Masterpiece – Drayton",
    "Surprise Symphony II – Haydn",
    "The Vengeance of Hell Boils in My Heart (Queen of the Night Aria) – Mozart",
    "Pledge to HRH – Dhamabutra",
    "William Tell Overture – Rossini",
    "Die Fledermaus Overture – Strauss II",
    "Can-Can – Offenbach",
    "The Swan – Saint-Saëns",
    "Habanera – Bizet",
    "Piano Concerto No.1 I – Tchaikovsky",
    "Flight of the Bumblebee – Rimsky-Korsakov",
    "One Fine Day – Puccini",
    "Entrance of the Gladiators – Fučík",
    "Vocalise – Rachmaninov",
    "Charlie Rutlage – Ives",
    "Pierrot Lunaire – Schoenberg",
    "The Rite of Spring – Stravinsky",
    "Sonata No.7 – Prokofiev",
    "China Gates – Adams",
    "The Map – Tan Dun"
]


# 🎤 Speak via TTS
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def find_matching_song(query):
    """Find the best matching song from the approved list"""
    query_lower = query.lower().strip()
    
    # Direct match first
    for song in APPROVED_SONGS:
        if query_lower in song.lower() or song.lower() in query_lower:
            return song
    
    # Fuzzy matching - find close matches
    matches = get_close_matches(query_lower, [s.lower() for s in APPROVED_SONGS], n=1, cutoff=0.4)
    if matches:
        # Find the original song name
        for song in APPROVED_SONGS:
            if song.lower() == matches[0]:
                return song
    
    return None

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
                    query = parse_command(command)
                    if len(query) < 2:
                        speak("พูดชื่อเพลงอีกครั้งนะครับ")
                        continue
                    
                    # Validate song is in approved list
                    matched_song = find_matching_song(query)
                    if matched_song:
                        print(f"✅ Matched to approved song: {matched_song}")
                        speak("ได้เลย กำลังหาเพลงให้")
                        url = search_youtube(matched_song)
                        if url:
                            play_audio_from_url(url)
                        else:
                            speak("ขอโทษครับ หาเพลงไม่เจอ")
                    else:
                        print(f"❌ Song not in approved list: {query}")
                        speak("ขอโทษครับ เพลงนี้ไม่อยู่ในรายการ กรุณาเลือกเพลงอื่น")
            except sr.UnknownValueError:
                print("❌ ไม่เข้าใจคำพูด")
            except sr.RequestError as e:
                print("🔌 Network error:", e)

if __name__ == "__main__":
    listen_for_tokky()
    


