import importlib
import pkgutil
import Tools

def load_tools():

    for module in pkgutil.iter_modules(Tools.__path__):

        name=module.name

        if name.startswith("_"):
            continue

        if name in {
            "tool",
            "tool_registry",
            "loader"
        }:
            continue

        importlib.import_module(
            f"Tools.{name}"
        )