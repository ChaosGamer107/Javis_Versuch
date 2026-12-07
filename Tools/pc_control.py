import os
from Tools.tool_registry import register_tool

def shutdown_pc():
    """Fährt den Windows-PC herunter."""
    os.system("shutdown /s /t 5")
    return "Der PC wird heruntergefahren."

register_tool(
    "shutdown_pc",
    "Fährt den Windows-PC herrunter.",
    shutdown_pc,
    requires_confirmation=True
)