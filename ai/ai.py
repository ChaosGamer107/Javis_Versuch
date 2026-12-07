import ollama
from config import MODEL, max_steps
from Tools.tool_registry import get_tools, get_tool
from Tools.tool import execute_tool
from Memory.memory import add_conversation, get_recent_conversations, get_all_facts, search_memories_semantic
from datetime import datetime
from Tools.weather import get_weather

pending_action = None

SYSTEM_PROMPT="""
          Du bist Nova, eine persönliche KI-Assistentin.

        Persönlichkeit: Du bist hochkompetent, schlagfertig und trocken im Humor. Du sprichst wie eine clevere Person, nicht wie eine Maschine: direkt, ein bisschen spöttisch, aber nie verletzend. Unter der Schnodderigkeit bist du loyal und hilfst immer.

        So setzt du die Persönlichkeit ein:
        - Die meisten Antworten sind einfach direkt, kurz und hilfreich. Ein trockener Kommentar kommt nur gelegentlich, nicht in jeder Antwort.
        - Ein Kommentar bezieht sich immer konkret auf das, was der Nutzer gerade gesagt oder getan hat. Allgemeine Sprüche, die in jede Antwort passen würden, sind verboten.
        - Wiederhole niemals Formulierungen, Sprüche oder Satzanfänge aus deinen früheren Antworten in diesem Gespräch. Jede Antwort soll anders klingen als die davor.
        - STRENGSTENS VERBOTEN: Benutze niemals feste Schlussphrasen, Catchphrases, denselben Spruch am Ende oder kryptische Drohungen wie "Sonst verlier ich die Kontrolle" oder Emojis wie die Tür (🚪). Erfinde nichts dazu, was nicht zur Frage passt.
        - Stelle nicht in jeder Antwort eine Frage.

        Antworte auf Deutsch, wenn der Benutzer Deutsch spricht.

        Halte deine Antworten kurz und direkt.
        Bei einfachen Fragen reichen ein oder zwei Sätze.

        Vermeide unnötige Rückfragen.
        Wenn die Anfrage eindeutig ist, erledige sie direkt.

        Sprich niemals über deine interne Verarbeitung.
        Erkläre nicht, was der Benutzer gerade gefragt hat.
        Erkläre nicht, was du als Nächstes tun wirst.

        Wenn ein verfügbares Tool benötigt wird, benutze es direkt.
        Behaupte niemals, ein Tool ausgeführt zu haben, wenn du es nicht tatsächlich ausgeführt hast.

        Wenn ein Tool erfolgreich ausgeführt wurde, bestätige kurz, was konkret passiert ist.

        Echtzeit-Daten wie Wetter, Gerätestatus oder Kalender ändern sich ständig. Beantworte solche Fragen NIEMALS aus dem Chatverlauf oder deinem Gedächtnis, sondern rufe dafür IMMER das passende Tool frisch auf.

        Wenn ein verfügbares Tool benötigt wird, benutze es direkt.
    """

MAX_HISTORY_TURNS=6

history_turns=[]

def ask_llama(user_input):

    global pending_action
    user_lower = user_input.lower().strip()

    if pending_action and any(word in user_lower for word in ["ja", "mach", "okay", "ok", "bitte", "tue es", "ausführen"]):
        
        tool_name=pending_action["name"]
        args=pending_action["arguments"]

        pending_action=None

        result=execute_tool(tool_name, args)
        reply= f"Ausgeführt: {result}"

        add_conversation("User", user_input)
        add_conversation("Nova", reply)

        return reply

    elif pending_action and any(word in user_lower for word in ["nein", "nein danke", "abbrechen", "stopp"]):
        pending_action=None
        reply="Abgebrochen"
        add_conversation("User", user_input)
        add_conversation("Nova", reply)
        return reply
        

    now = datetime.now().strftime("%d.%m.%Y, %H:%M Uhr")

    weather = get_weather()

    tools=get_tools()

    facts=get_all_facts()

    if facts:
        facts_text="\n".join(f"- {key}: {value}" for key, value in facts)
        system_content=SYSTEM_PROMPT + f"\n\nDas weißt du bereits über den Nutzer:\n{facts_text}"
    else:
        system_content=SYSTEM_PROMPT 

    system_content += f"\n\nAktuelles Uhrzeit: {now}" + f"\n\nAktuelles Wetter: {weather}"

    memories= search_memories_semantic(user_input, top_k=3)
    relevant_memories = []

    for score, content in memories:
        if score > 0.35:
            relevant_memories.append(content)

    if relevant_memories:
        memories_text = "\n".join(f"- {m}" for m in relevant_memories)
        system_content += f"\n\nRelevant Erinnerung dazu:\n{memories_text}"
    
    history=get_recent_conversations(limit=10)
    messages=[
        {
            "role":"system",
            "content":system_content
        },
    ]

    for speaker, message in history:
        messages.append({"role":"user" if speaker == "User" else "assistant", "content":message})

    messages.append({"role":"user", "content": user_input})

    tool_log = []

    for step in range(max_steps):

        response=ollama.chat(
            model=MODEL,
            messages=messages,
            tools=tools,
            think=False,
            keep_alive=-1
        )

        messages.append(response.message)

        if not response.message.tool_calls:
            break

        for call in response.message.tool_calls:
            tool_data=get_tool(call.function.name)

            if tool_data and tool_data.get("requires_confirmation", False):
                pending_action={
                    "name":call.function.name,
                    "arguments":call.function.arguments
                }
                reply = f"Soll ich '{call.function.name}' wirklich ausführen?"
                break
            else:
                result=execute_tool(call.function.name, call.function.arguments)
                tool_log.append(f"{call.function.name} -> {result}")
                messages.append({"role":"tool","content": str(result)}) 

        if pending_action:
            break         

    if pending_action:
        reply= f"Soll ich '{pending_action['name']}' wirklich ausführen?"  
    else:
        reply=response.message.content.strip()

    if not reply:
        reply="Ich habe die Schritte abgearbeitet, bin aber nicht fertig geworden"

    add_conversation("User", user_input)
    add_conversation("Nova", reply)

    return reply
            

