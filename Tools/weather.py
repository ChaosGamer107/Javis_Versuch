import requests
from Tools.tool_registry import register_tool

def get_weather(city="Eisenhüttenstadt"):
    """Liefert das aktueller Wetter für eine Stadt.
    
    Args:
        city: Name der Stadt, z.B. "Eisenhüttenstadt", "Berlin", "München" oder "Hamburg".
    """
    url = f"https://wttr.in/{city}?format=%C,+%t,+Wind+%w&lang=de"
    response = requests.get(url, timeout=5)
    return f"Wetter in {city}: {response.text.strip()}"

register_tool(
    "get_weather",
    "Gibt das aktueller Wetter für eine Stadt zurück.",
    get_weather
)