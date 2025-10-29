from pathlib import Path

NOTES_DIR = "G:\My Drive\Obsidian\Jeremy's Brain"

def load_notes(dirpath):
    texts = []
    files = []
    for p in Path(dirpath).rglob("*.md"):
        txt = p.read_text(encoding="utf-8")
        texts.append(txt)
        files.append(str(p))
    return texts, files