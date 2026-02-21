import speech_recognition as sr
import os
import webbrowser
import google.generativeai as genai
import datetime
import pyttsx3
import subprocess
import sys
import shutil
import tkinter as tk
from tkinter import scrolledtext, ttk
import threading

# 🔹 Set up Gemini API Key (Replace with your actual API key)
GEMINI_API_KEY = "AIzaSyAj4xwcLOAgS-bUI8S0iGyUKXADX0PcOL4"  # <--- PUT YOUR API KEY HERE

genai.configure(api_key=GEMINI_API_KEY)

chatStr = ""

# 🔹 Initialize Text-to-Speech Engine
engine = pyttsx3.init()

def say(text):
    engine.say(text)
    engine.runAndWait()

def chat(query):
    global chatStr
    print(chatStr)

    chatStr += f"User: {query}\nJarvis: "

    try:
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(chatStr)

        if hasattr(response, "text"):
            reply = response.text.strip()
        else:
            reply = "Sorry, I didn't get that."

        chatStr += f"{reply}\n"

        say(reply)
        return reply

    except Exception as e:
        print("Error:", e)
        return "Sorry, an error occurred."

def ai(prompt):
    try:
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(prompt)

        if hasattr(response, "text"):
            text = f"AI Response: {response.text.strip()}"
        else:
            text = "AI couldn't generate a response."

        safe_filename = "".join(c for c in prompt[:20] if c.isalnum() or c in (" ", "_")).rstrip()

        if not os.path.exists("GeminiAI"):
            os.mkdir("GeminiAI")

        with open(f"GeminiAI/{safe_filename}.txt", "w") as f:
            f.write(text)

        say(text)
        return text

    except Exception as e:
        print("Error:", e)
        return "AI response error."

def search_web(query):
    search_url = f"https://www.google.com/search?q={query}"
    webbrowser.open(search_url)
    say(f"Searching the web for {query}")

def open_file_or_folder(path):
    try:
        if os.path.exists(path):
            if os.path.isfile(path):
                if sys.platform.startswith('win'):
                    subprocess.Popen([path], shell=True)
                elif sys.platform.startswith('darwin'):
                    subprocess.Popen(['open', path])
                else:
                    subprocess.Popen(['xdg-open', path])  # Or try directly
                say(f"Opening file: {path}")
            elif os.path.isdir(path):
                if sys.platform.startswith('win'):
                    os.startfile(path)
                elif sys.platform.startswith('darwin'):
                    subprocess.Popen(['open', path])
                else:
                    subprocess.Popen(['xdg-open', path])
                say(f"Opening folder: {path}")
            else:
                say(f"I can't determine if '{path}' is a file or folder.")
        else:
            say(f"File or folder '{path}' not found.")

    except Exception as e:
        say(f"Error opening '{path}': {e}")

def open_local_application(app_name):
    try:
        common_paths = [
            "C:\\Program Files",
            "C:\\Program Files (x86)",
            "C:\\Users\\kittu\\AppData\\Local",  # <--- ADAPT THESE PATHS
            "C:\\Users\\kittu\\AppData\\Roaming\\Microsoft\\Windows\\Start Menu\\Programs"
        ]

        for path in common_paths:
            for root, _, files in os.walk(path):
                for file in files:
                    if file.lower().startswith(app_name.lower()) and file.lower().endswith((".exe", ".app", ".lnk")):  # .lnk for shortcuts
                        app_path = os.path.join(root, file)
                        if os.path.isfile(app_path) and os.access(app_path, os.X_OK):  # Check executable
                            if sys.platform.startswith('win'):
                                subprocess.Popen([app_path])
                            elif sys.platform.startswith('darwin'):
                                subprocess.Popen(['open', app_path])
                            else:
                                subprocess.Popen([app_path])
                            say(f"Opening {app_name}...")
                            return

        if not sys.platform.startswith('win'):  # Linux/macOS which
            try:
                app_path = shutil.which(app_name.lower())
                if app_path:
                    subprocess.Popen([app_path])
                    say(f"Opening {app_name}...")
                    return
            except FileNotFoundError:
                pass

        say(f"Application '{app_name}' not found.")

    except Exception as e:
        say(f"Error opening application '{app_name}': {e}")


# 🔹 GUI Setup
root = tk.Tk()
root.title("Jarvis A.I")

chat_log = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=20, width=60)
chat_log.pack(padx=10, pady=10)

input_label = ttk.Label(root, text="Enter Command:")
input_label.pack(pady=(0, 5))

input_entry = ttk.Entry(root, width=50)
input_entry.pack(pady=(0, 10))

def send_command():
    query = input_entry.get().lower()
    input_entry.delete(0, tk.END)
    process_query(query)

send_button = ttk.Button(root, text="Send", command=send_command)
send_button.pack()

listening = False
recognizer = sr.Recognizer()

def start_listening():
    global listening
    listening = True
    listening_button.config(text="Stop Listening")
    threading.Thread(target=listen_continuously, daemon=True).start()

def stop_listening():
    global listening
    listening = False
    listening_button.config(text="Start Listening")

listening_button = ttk.Button(root, text="Start Listening", command=start_listening)
listening_button.pack(pady=(10, 0))

def listen_continuously():
    global listening
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        while listening:
            try:
                audio = recognizer.listen(source, timeout=5)
                query = recognizer.recognize_google(audio, language="en-in").lower()
                chat_log.insert(tk.END, f"User (Voice): {query}\n")
                process_query(query)
            except sr.UnknownValueError:
                pass
            except sr.RequestError as e:
                chat_log.insert(tk.END, f"Could not request results from Google Speech Recognition service; {e}\n")
                stop_listening()
            except sr.WaitTimeoutError:
                pass

def process_query(query):
    chat_log.insert(tk.END, f"User: {query}\n")

    sites = {
    "youtube": "https://www.youtube.com",
    "wikipedia": "https://www.wikipedia.com",
    "google": "https://www.google.com",
    "spotify": "https://open.spotify.com/",
    "linkedin": "https://in.linkedin.com/",
    "gmail": "https://mail.google.com",
    "duolingo": "https://www.duolingo.com/",
    "stackoverflow": "https://stackoverflow.com",
    "github": "https://github.com",
    "khanacademy": "https://www.khanacademy.org",
    "coursera": "https://www.coursera.org",
    "edx": "https://www.edx.org",
    "quizlet": "https://quizlet.com/",
    "notion": "https://www.notion.so",
    "evernote": "https://www.evernote.com",
    "google_drive": "https://drive.google.com",
    "dropbox": "https://www.dropbox.com",
    "onedrive": "https://onedrive.live.com",
    "moodle": "https://moodle.org",
    "ted": "https://www.ted.com",
    "academia": "https://www.academia.edu",
    "researchgate": "https://www.researchgate.net",
    "scribd": "https://www.scribd.com",
    "medium": "https://www.medium.com",
    "zoom": "https://zoom.us",
    "microsoft_office": "https://www.office.com",
    "wordcounter": "https://wordcounter.net",
    "google_scholar": "https://scholar.google.com",
    "plagscan": "https://www.plagscan.com",
    "grammarly": "https://www.grammarly.com",
    "canva": "https://www.canva.com",
    "slack": "https://slack.com",
    "trello": "https://trello.com",
    "microsoft_teams": "https://www.microsoft.com/en-us/microsoft-teams/group-chat-software",
    "tutor.com": "https://www.tutor.com",
    "chegg": "https://www.chegg.com",
    "sparknotes": "https://www.sparknotes.com",
    "wolfram_alpha": "https://www.wolframalpha.com",
    "duolingo": "https://www.duolingo.com/",
    "metacritic": "https://www.metacritic.com",
    "purdue_owl": "https://owl.purdue.edu",
    "worldcat": "https://www.worldcat.org",
    "slideshare": "https://www.slideshare.net",
    "zoom": "https://zoom.us",
    "dictionary": "https://www.dictionary.com",
    "thesaurus": "https://www.thesaurus.com",
    "rhymezone": "https://www.rhymezone.com",
    "wolfram_alpha": "https://www.wolframalpha.com",
    "overleaf": "https://www.overleaf.com",
    "zotero": "https://www.zotero.org",
    "refworks": "https://www.refworks.com",
    "scrivener": "https://www.literatureandlatte.com/scrivener/overview",
    "teachable": "https://teachable.com",
    "brainly": "https://brainly.com",
    "openai": "https://www.openai.com",
    "stackexchange": "https://stackexchange.com",
    "quora": "https://www.quora.com",
    "theconversation": "https://theconversation.com",
    "pdfescape": "https://www.pdfescape.com",
    "smallpdf": "https://www.smallpdf.com",
    "pdf2go": "https://www.pdf2go.com",
    "docdroid": "https://www.docdroid.net",
    "grapher": "https://www.grapher.com",
    "simplymaths": "https://www.simplymaths.com",
    "webmd": "https://www.webmd.com",
    "healthline": "https://www.healthline.com",
    "medlineplus": "https://medlineplus.gov",
    "ted_ed": "https://ed.ted.com",
    "edutopia": "https://www.edutopia.org",
    "coursera": "https://www.coursera.org",
    "skillshare": "https://www.skillshare.com",
    "udemy": "https://www.udemy.com",
    "futurelearn": "https://www.futurelearn.com",
    "linkedin_learning": "https://www.linkedin.com/learning",
    "brightstorm": "https://www.brightstorm.com",
    "khanacademy": "https://www.khanacademy.org",
    "newyorktimes": "https://www.nytimes.com",
    "bbc": "https://www.bbc.com",
    "theguardian": "https://www.theguardian.com",
    "reddit": "https://www.reddit.com",
    "hbr": "https://hbr.org",
    "inc": "https://www.inc.com",
    "forbes": "https://www.forbes.com",
    "medium": "https://www.medium.com",
    "bloomberg": "https://www.bloomberg.com",
    "nytimes": "https://www.nytimes.com",
    "entrepreneur": "https://www.entrepreneur.com",
    "timeshighereducation": "https://www.timeshighereducation.com",
    "springer": "https://www.springer.com",
    "nasa": "https://www.nasa.gov",
    "bbc_education": "https://www.bbc.co.uk/education",
    "tedx": "https://www.ted.com/tedx",
    "openai_gpt": "https://www.openai.com",
    "explainxkcd": "https://www.explainxkcd.com",
    "google_keep": "https://keep.google.com",
    "instapaper": "https://www.instapaper.com",
    "pocket": "https://getpocket.com",
    "readability": "https://www.readability.com",
    "zoom_info": "https://www.zoominfo.com",
    "grubhub": "https://www.grubhub.com",
    "ubereats": "https://www.ubereats.com",
    "airbnb": "https://www.airbnb.com",
    "tripadvisor": "https://www.tripadvisor.com",
    "amazon": "https://www.amazon.in/",
    "netflix:": "https://www.netflix.com/in/",
    "amazon prime": "https://www.primevideo.com/storefront/ref=atv_dl_rdr",
}

    for site, url in sites.items():
        if f"open {site}" in query:
            say(f"Opening {site} sir...")
            webbrowser.open(url)
            chat_log.insert(tk.END, f"Jarvis: Opening {site}\n")
            return

    if "open music" in query:
        musicPath = "C:\\Users\\kittu\\Music\\your-music.mp3"  # <--- PUT YOUR MUSIC PATH HERE
        if os.path.exists(musicPath):
            os.system(f'start {musicPath}')
            chat_log.insert(tk.END, f"Jarvis: Opening Music\n")
        else:
            reply = chat(query)
            chat_log.insert(tk.END, f"Jarvis: {reply}\n")
            return


root.mainloop()