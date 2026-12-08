# Obsidian + GitHub Workflow Setup

This repository is pre-configured as an **Obsidian Vault** (`.obsidian/`) with **100% GitHub-compatible Markdown settings**.

---

## 1. Open This Repo in Obsidian
1. Install/Open **Obsidian** on your PC/Laptop.
2. Click **Open folder as vault** → select this repository folder (`CyberSecurity`).
3. Everything is already configured in `.obsidian/`:
   - **Standard Markdown Links (`useMarkdownLinks: true`):** Links created in Obsidian automatically work on GitHub too.
   - **Relative Paths (`newLinkFormat: relative`):** Keeps all internal links portable.
   - **Attachments Folder (`assets/`):** Pasted images/screenshots automatically save to `assets/`.
   - **Templates Folder (`_templates/`):** Insert [_templates/note-template.md](_templates/note-template.md) via **Insert template** (`Ctrl + P` → *Templates: Insert template*).

---

## 2. Useful Obsidian Shortcuts
- `Ctrl + O` — Quick Switcher (jump to any note instantly)
- `Ctrl + Shift + F` — Search across all notes & commands
- `Ctrl + G` — Open Graph View
- `Ctrl + E` — Toggle Reading / Live Preview mode

---

## 3. Syncing with GitHub

### Option A: Terminal (Simple & Reliable)
```bash
git add .
git commit -m "Update notes"
git push
```

### Option B: Auto-Sync Inside Obsidian (Obsidian Git Plugin)
1. In Obsidian: **Settings → Community Plugins → Turn on community plugins**.
2. Click **Browse** → search **`Git`** (by Vinzent / Denis Olehov) → **Install & Enable**.
3. Now you can press `Ctrl + P` → **Git: Commit-and-sync** (or enable auto backup interval in plugin settings).
