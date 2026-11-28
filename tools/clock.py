from datetime import datetime
from Tools.tool_registry import register_tool

def get_time():
    """Liefert Datum und Uhrzeit."""
    now=datetime.now()
    return(f"{now.strftime('%H:%M')} Uhr")

register_tool(
    "get_time",
    "Wenn jemand nach Uhrzeit oder Datum fragt, nenne genau diese Angaben.",
    get_time
)
