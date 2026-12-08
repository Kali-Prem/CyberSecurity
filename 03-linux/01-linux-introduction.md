# Introduction to Linux

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/WwRnWz_7Y_m0mdn_HVUK_?mode=page)

---

## Overview
Linux is a family of **open-source, Unix-like operating systems** based on the **Linux kernel**, first released by **Linus Torvalds on September 17, 1991**.

### Key Features
- **Open-Source:** Source code is freely available to view, modify, and distribute.
- **Modular Kernel:** Manages hardware, memory, processes, and device communication.
- **Multitasking & Multiuser:** Multiple users can run processes simultaneously (`ps`, `top`, `kill`).
- **Security & Permissions:** Robust `read`, `write`, `execute` permissions for Owner, Group, and Others.
- **Package Management:** `apt` (Debian/Ubuntu), `rpm` / `yum` / `dnf` (RHEL/CentOS/Fedora), `pacman` (Arch).

### Popular Distributions
- **Ubuntu / Debian:** User-friendly & rock-solid stability for desktops/servers.
- **RHEL / CentOS / Rocky Linux / Fedora:** Enterprise & Red Hat ecosystem.
- **Arch Linux:** Minimalist, rolling-release, highly customizable.
- **Kali Linux / Parrot OS:** Specialized for cybersecurity & ethical hacking.

---

## Linux Shells
A **shell** is a CLI interpreter between the user and the OS.

| Shell | Description |
| :--- | :--- |
| **Bash** | Bourne Again Shell — default on most distros & Kali |
| **Sh** | Original lightweight Bourne Shell |
| **Zsh** | Powerful, customizable (plugins, themes, auto-completion) |
| **Fish** | Friendly Interactive Shell (autosuggestions, syntax highlighting) |
| **Csh / Tcsh / Ksh** | C-like / Korn shells for scripting and legacy compatibility |

```bash
echo $SHELL              # Check current default shell
chsh -s /bin/zsh         # Change default shell to zsh
```

---

## Linux Directory Structure (FHS)

| Directory | Purpose |
| :--- | :--- |
| `/` | Root directory (top-level) |
| `/bin` | Essential user command binaries (`ls`, `cp`, `mv`, `cat`) |
| `/sbin` | System administration binaries (`fsck`, `reboot`, `iptables`) |
| `/boot` | Kernel (`vmlinuz`), initrd, GRUB config (`grub.cfg`) |
| `/dev` | Device files (`sda`, `tty`, `usb`) |
| `/etc` | System-wide configuration files (`passwd`, `fstab`, `ssh/sshd_config`) |
| `/home` | Personal home directories (`/home/kali/`) |
| `/root` | Root superuser home directory |
| `/lib` | Essential shared libraries (`libc.so.6`) |
| `/media` / `/mnt` | Auto-mounted removable media / manual mount points |
| `/opt` | Optional third-party software |
| `/proc` | Virtual filesystem for running processes & kernel info (`/proc/cpuinfo`) |
| `/run` | Temporary runtime data cleared at boot |
| `/srv` | Service data (`/srv/www`, `/srv/ftp`) |
| `/tmp` | Temporary files (cleared on reboot) |
| `/usr` | User binaries, libraries, and shared data (`/usr/bin`, `/usr/share`) |
| `/var` | Variable data & logs (`/var/log/syslog`, `/var/log/auth.log`, `/var/www`) |

### Kali Linux-Specific Directories
- `/usr/share/exploitdb` — Exploit Database repository
- `/usr/share/metasploit-framework` — Metasploit Framework
- `/usr/share/wordlists` — Wordlists (`rockyou.txt`, etc.) for Hydra, John, etc.
