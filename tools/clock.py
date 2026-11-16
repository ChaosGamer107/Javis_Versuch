from datetime import datetime
from tools.tool_registry import register_tool

WEEKDAYS=["Montag","Dienstag","Mittwoch","Donnerstag","Freitag","Samstag","Sonntag"]
MONTHS=["Januar","Februar","März","April","Mai","Juni","July","August","September","Oktober","November","Dezember"]


def get_time():
    """Liefert Datum und Uhrzeit."""
    now=datetime.now()
    return(
            f"{WEEKDAYS[now.weekday()]}, {now.day}. {MONTHS[now.month-1]} {now.year}"
            f"{now.strftime('%H:%M')} Uhr"
        )

register_tool(
    "get_time",
    "Wenn jemand nach Uhrzeit oder Datum fragt, nenne genau diese Angaben.",
    get_time
)
