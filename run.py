
# import speech_recognition as sr
# import os
# import webbrowser
# import google.generativeai as genai
# import datetime
# import pyttsx3

# # 🔹 Set up Gemini API Key (Replace with your actual API key)
# GEMINI_API_KEY = "AIzaSyDmYD2wZeQXbTnhsN59UQ2PriQrm1mC4Dw"
# genai.configure(api_key=GEMINI_API_KEY)

# chatStr = ""

# # 🔹 Initialize Text-to-Speech Engine (Windows fix)
# engine = pyttsx3.init()

# def say(text):
#     """Make the system speak the given text."""
#     engine.say(text)
#     engine.runAndWait()

# def chat(query):
#     """Handles conversational AI using Google Gemini."""
#     global chatStr
#     print(chatStr)

#     chatStr += f"User: {query}\nJarvis: "

#     try:
#         model = genai.GenerativeModel("gemini-pro")
#         response = model.generate_content(chatStr)
        
#         if hasattr(response, "text"):
#             reply = response.text.strip()
#         else:
#             reply = "Sorry, I didn't get that."

#         chatStr += f"{reply}\n"

#         say(reply)
#         return reply

#     except Exception as e:
#         print("Error:", e)
#         return "Sorry, an error occurred."

# def ai(prompt):
#     """Handles AI responses and saves them in a file."""
#     try:
#         model = genai.GenerativeModel("gemini-pro")
#         response = model.generate_content(prompt)

#         if hasattr(response, "text"):
#             text = f"AI Response: {response.text.strip()}"
#         else:
#             text = "AI couldn't generate a response."

#         # 🔹 Ensure safe filename by replacing invalid characters
#         safe_filename = "".join(c for c in prompt[:20] if c.isalnum() or c in (" ", "_")).rstrip()

#         if not os.path.exists("GeminiAI"):
#             os.mkdir("GeminiAI")

#         with open(f"GeminiAI/{safe_filename}.txt", "w") as f:
#             f.write(text)

#         say(text)
#         return text

#     except Exception as e:
#         print("Error:", e)
#         return "AI response error."

# def takeCommand():
#     """Capture voice input and convert it to text."""
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         audio = r.listen(source)

#         try:
#             print("Recognizing...")
#             query = r.recognize_google(audio, language="en-in")
#             print(f"User said: {query}")
#             return query
#         except Exception:
#             return "Some Error Occurred. Sorry from Jarvis."

# def search_web(query):
#     """Open a browser and search for the given query."""
#     search_url = f"https://www.google.com/search?q={query}"
#     webbrowser.open(search_url)
#     say(f"Searching the web for {query}")

# if __name__ == '__main__':
#     print('Welcome to Jarvis A.I')
#     say("Jarvis A.I")

#     while True:
#         query = takeCommand().lower()

#         sites = {
#             "youtube": "https://www.youtube.com",
#             "wikipedia": "https://www.wikipedia.com",
#             "google": "https://www.google.com",
#             "spotify":"https://open.spotify.com/",
#             "linkedin": "https://in.linkedin.com/",
#         }

#         for site, url in sites.items():
#             if f"open {site}" in query:
#                 say(f"Opening {site} sir...")
#                 webbrowser.open(url)

#         if "open music" in query:
#             musicPath = "C:\\Users\\kittu\\Music\\your-music.mp3"  # 🔹 Change to your actual music file path
#             os.system(f'start {musicPath}')  # 🔹 Works for Windows

#         elif "the time" in query:
#             hour = datetime.datetime.now().strftime("%H")
#             minute = datetime.datetime.now().strftime("%M")
#             say(f"Sir, the time is {hour} hours and {minute} minutes.")

#         elif "using artificial intelligence" in query:
#             ai(query)

#         elif "jarvis quit" in query:
#             say("Goodbye, sir!")
#             exit()

#         elif "reset chat" in query:
#             chatStr = ""

#         # 🔹 New Feature: Search the Web
#         elif "what is" in query or "who is" in query or "search for" in query:
#             search_query = query.replace("what is", "").replace("who is", "").replace("search for", "").strip()
#             search_web(search_query)

#         else:
#             print("Chatting...")
#             chat(query)






# ******************************************************* MAIN CODE ********************************************************
import speech_recognition as sr
import os
import webbrowser
import google.generativeai as genai
import datetime
import pyttsx3
import subprocess
import sys
import shutil

# # 🔹 Set up Gemini API Key (Replace with your actual API key)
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
        model = genai.GenerativeModel("gemini-1.5-flash")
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

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except Exception:
            return "Some Error Occurred. Sorry from Jarvis."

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


if __name__ == '__main__':
    print('Welcome to Jarvis A.I')
    say("Jarvis A.I")

    while True:
        query = takeCommand().lower()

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

        if "open music" in query:
            musicPath = "C:\\Users\\kittu\\Music\\your-music.mp3"  # <--- PUT YOUR MUSIC PATH HERE
            if os.path.exists(musicPath):
                os.system(f'start {musicPath}')  # Windows
            else:
                say(f"Music file not found at: {musicPath}")

        elif "the time" in query:
            hour = datetime.datetime.now().strftime("%H")
            minute = datetime.datetime.now().strftime("%M")
            say(f"Sir, the time is {hour} hours and {minute} minutes.")

        elif "using artificial intelligence" in query:
            ai(query)

        elif "sleep " in query:
            say("Goodbye, sir!")
            exit()

        elif "reset chat" in query:
            chatStr = ""

        elif "what is" in query or "who is" in query or "search for" in query:
            search_query = query.replace("what is", "").replace("who is", "").replace("search for", "").strip()
            search_web(search_query)

        elif "open file" in query:
            file_name = query.replace("open file", "").strip()
            if os.path.exists(file_name):
                file_path = file_name
            else:
                default_dir = "C:\\Users\\kittu\\Documents"  # <--- PUT YOUR DOCUMENTS PATH HERE
                file_path = os.path.join(default_dir, file_name)
            open_file_or_folder(file_path)

        elif "open folder" in query:
            folder_name = query.replace("open folder", "").strip()
            if os.path.exists(folder_name):
                folder_path = folder_name
            else:
                default_dir = "C:\\Users\\kittu\\Documents"  # <--- PUT YOUR DOCUMENTS PATH HERE
                folder_path = os.path.join(default_dir, folder_name)
            open_file_or_folder(folder_path)


        elif "open application" in query or "open app" in query:
            app_name = query.replace("open application", "").replace("open app", "").strip()
            open_local_application(app_name)

        else:
            print("Chatting...")
            chat(query)