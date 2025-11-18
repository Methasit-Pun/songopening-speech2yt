import speech_recognition as sr
import pyttsx3
import subprocess
from yt_dlp import YoutubeDL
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
                    song_request = parse_command(command)
                    print("🎙️ Request:", song_request)
                    
                    # Validate song is in approved list
                    matched_song = find_matching_song(song_request)
                    if matched_song:
                        print(f"✅ Matched to approved song: {matched_song}")
                        speak("ได้เลย กำลังเปิดเพลงให้")
                        url = search_youtube(matched_song)
                        if url:
                            play_audio_from_url(url)
                        else:
                            speak("หาเพลงไม่เจอ ลองใหม่อีกครั้งนะ")
                    else:
                        print(f"❌ Song not in approved list: {song_request}")
                        speak("ขอโทษครับ เพลงนี้ไม่อยู่ในรายการ กรุณาเลือกเพลงอื่น")
            except sr.UnknownValueError:
                print("❌ ไม่เข้าใจคำพูด")
            except sr.RequestError as e:
                print("🔌 Error:", e)

if __name__ == "__main__":
    listen_for_tokky()
