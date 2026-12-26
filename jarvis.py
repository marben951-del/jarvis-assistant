import os
import webbrowser

apps = {
    "chrome": "chrome",
    "brave": "brave",
    "notepad": "notepad",
    "calc": "calc",
    "word": "winword",
    "excel": "excel",
    "vscode": "code",
    "cmd": "cmd",
    "files": "explorer",
    "settings": "ms-settings:",
}

sites = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "claude": "https://claude.ai",
}

while True:
    amr = input("Mar: ").lower().split()

    if "stop" in amr:
        print("Jarvis: بسلامة")
        break

    for smiya in amr:
        if smiya in apps:
            os.system("start " + apps[smiya])
            break
        if smiya in sites:
            webbrowser.open(sites[smiya])
            break
    else:
        print("Jarvis:  ما فهمتش")