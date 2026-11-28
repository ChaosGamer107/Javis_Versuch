import threading
import gui
from Tools.loader import load_tools
from Speech.speech import speak, listen
from Memory.memory import init_db
from Tools.tool_registry import get_tool
from Apps.apps import load_programs
from AI.ai import ask_llama

load_programs()

load_tools()

init_db()

print("Nova ist bereit!")

def nova_loop():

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
