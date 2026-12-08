# Linux Text Editors

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/33Bd8lKE54?mode=page)

---

## Overview of Common Editors
- **`cat`** — Create, view, or append to files from CLI (non-interactive).
- **`nano`** — Beginner-friendly CLI text editor (shortcuts shown at bottom).
- **`vim`** — Powerful modal CLI text editor.
- **`gedit` / `mousepad`** — GUI text editors (RHEL / Kali).

---

## 1. `cat` & `gedit` / `nano`

```bash
cat > file_1.txt        # Create/overwrite file (Ctrl+D to save)
cat >> file_1.txt       # Append to file
cat file_1.txt          # View file contents

gedit file_1.txt        # Open in Gedit (GUI)
nano file_1.txt         # Open in Nano (CLI)
```

---

## 2. `vim` Cheatsheet

Open or create a file: `vim filename.txt`

### Modes
- **Command Mode** (default — press `Esc` to return here)
- **Insert Mode** (press `i` to type text)
- **Execution / Ex Mode** (press `:` from Command Mode)

### Execution Mode Commands (`:`)
| Command | Action |
| :--- | :--- |
| `:w` | Save file |
| `:q` | Quit |
| `:wq` | Save and quit |
| `:wq!` | Force save and quit |
| `:set nu` | Show line numbers |
| `:<number>` | Jump to line number |
| `/<text>` | Search forward |
| `:%s/old/new/g` | Replace all occurrences |
| `:%s/old/new/gc` | Replace interactively (confirm each) |
| `:!<cmd>` | Run shell command inside Vim |

### Command Mode Shortcuts
| Key | Action |
| :--- | :--- |
| `i` / `I` | Insert before cursor / at start of line |
| `A` | Append at end of line |
| `o` / `O` | Open new line below / above |
| `dd` / `yy` / `p` | Delete line / Yank (copy) line / Paste |
| `u` / `Ctrl + r` | Undo / Redo |
| `Ctrl + f` / `Ctrl + b` | Page down / Page up |
| `Ctrl + d` / `Ctrl + u` | Half-page down / up |
