from datetime import datetime
from Tools.tool_registry import register_tool

def get_time():
    """Liefert Datum und Uhrzeit."""
    now=datetime.now()
    return(f"{now.strftime('%H:%M')} Uhr")

register_tool(
    "get_time",
    "Gibt die aktuelle Live-Uhrzeit zurück. Muss bei jeder Zeitfrage neu aufgerufen werden.",
    get_time
)
