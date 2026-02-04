# 📌 Sticky Notepad

A minimal, always-on-top notepad for Windows. Pin your notes above all other windows while you work.

![Sticky Notepad Screenshot](image.png)

## Features

- **📌 Always-on-Top** - Toggle sticky mode to keep notes visible
- **💾 Save/Open** - Basic file operations (Ctrl+S, Ctrl+O)
- **Clean Design** - Minimalist white interface
- **Lightweight** - Single exe, no installation required

## Download

Grab the latest `StickyNotepad.exe` from [Releases](../../releases).

## Usage

1. Run `StickyNotepad.exe`
2. Click 📌 to toggle sticky mode (green = ON)
3. Type your notes - they stay on top!

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` | Save |
| `Ctrl+O` | Open |

## Build from Source

```bash
# Requires Python 3.x
pip install pyinstaller
python -m PyInstaller --onefile --windowed --name "StickyNotepad" sticky_notepad_lite.py
```

Output: `dist/StickyNotepad.exe`

## License

MIT
