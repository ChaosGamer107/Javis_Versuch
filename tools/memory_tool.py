from Tools.tool_registry import register_tool
from Memory.memory import save_fact, add_semantic_memory

def remember_memory(content):
    """Speichert eine ausführliche Erinnerung, Vorliebe oder Ereignis im Langzeitgedächtnis.
    
    Args:
        content: Ein ganzer, klarer Satz über das, was gemerkt werden soll, z.B."Der Nutzer spielt donnerstags Volleyball."
    """
    add_semantic_memory(content)
    return f"Erinnerung gespeichert: {content}"

def remember_fact(key, value):
    """Speichert eine Information über den Nutzer dauerhaft im Langzeitgedächtnis.

    Args:
        key: Kurzes Stichwort für die Information, z.B. "Lieblingsfarbe" oder "beruf".
        value: Der zu speichernde Inhalt, z.B. "blau" oder "Student".
    """
    save_fact(key, value)
    return f"Gemerkt: {key} = {value}"

register_tool(
    "remember_fact",
    "Speicher eine Information über den Nutzer dauerhaft, wenn der Nutzer explizit darum bittet (z.B. 'merk dir, dass...').",
    remember_fact
)

register_tool(
    "remember_memory",
    "Speichert eine ausführliche Erinnerung, Vorliebe oder Ereignis im Langzeitgedächtnis.",
    remember_memory
)