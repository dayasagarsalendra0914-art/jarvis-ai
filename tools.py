import datetime
import os
import subprocess
import webbrowser

ALLOWED_APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "vscode": "code",
}

def execute_local_tool(command: str) -> str | None:
    cmd = command.lower().strip()

    if "time" in cmd:
        return f"It is {datetime.datetime.now().strftime('%I:%M %p')}."

    for name, exe in ALLOWED_APPS.items():
        if f"open {name}" in cmd:
            subprocess.Popen(exe, shell=False)
            return f"Opening {name}."

    if "open github" in cmd:
        webbrowser.open("https://github.com")
        return "Opening GitHub."

    if "screenshot" in cmd:
        os.startfile("ms-screenclip:")
        return "Opening Snipping Tool."

    return None
