import subprocess
import time
import requests
import threading
import gui
from Tools.loader import load_tools
from Speech.speech import speak, listen
from Memory.memory import init_db
from Tools.tool_registry import get_tool
from Apps.apps import load_programs
from AI.ai import ask_llama

def ensure_ollam_running():
    try:
        requests.get("https://localhost:11434", timeout=1)
        print("Ollama läuft bereits")
    except requests.exceptions.RequestException:
        print("Starte Ollama im Hintergrund.")
        subprocess.Popen(
            ["ollama", "server"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        for _ in range(10):
            try:
                requests.get("https://localhost:11434")
                print("Ollama läuft bereits")
                return
            except requests.exceptions.RequestException:
                time.sleep(0.5)

ensure_ollam_running()

load_programs()

load_tools()

init_db()

print("Nova ist bereit!")

def nova_loop():

    briefing = ask_llama("Begrüße mich kurz mit der aktuellen Uhrzeit und dem Wetter.")
    print("Nova:", briefing)
    speak(briefing)

    while True:

        user_input=listen()

        if not user_input:
            continue

        if user_input.lower() in ["beenden", "stopp", "exit"]:
            break

        reply=ask_llama(user_input)

        print("Nova:", reply)

        speak(reply)

threading.Thread(target=nova_loop, daemon=True).start()
print("Öffne Fenster...")
gui.run()
