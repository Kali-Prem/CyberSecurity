# User and Group Management

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/pW3pv77WC4?mode=page)

---

## Overview
- **User Types:** System User, Superuser / Root (`#`, UID/GID `0`), Standard User (`$`, UID/GID `1000+`; UIDs `1–999` reserved for system accounts).
- **Important Files:**
  - `/etc/passwd` — User account info
  - `/etc/group` — Group info
  - `/etc/shadow` — Encrypted user passwords
  - `/etc/skel/` — Default skeleton files copied to new user home directories (`.bashrc`, `.bash_profile`, `.bash_logout`)

---

## Basic User & Group Commands

```bash
useradd <username>          # Create user with default settings
passwd <username>           # Set/change user password
groupadd <groupname>        # Create a new group
groups                      # Check current user's groups
groups <username>           # Check specific user's groups
id <username>               # Check UID, GID, and groups
id -u <username>            # Check UID only
id -g <username>            # Check GID only
su <username>               # Switch user
exit                        # Exit switched user session
```

---

## Creating Users with Custom Properties (`useradd`)

| Flag | Purpose | Example |
| :--- | :--- | :--- |
| `-g` | Primary group | `useradd -g dev alice` |
| `-G` | Secondary group(s) | `useradd -G sudo,docker alice` |
| `-d` | Custom home directory | `useradd -d /opt/alice alice` |
| `-s` | Login shell | `useradd -s /bin/bash alice` |
| `-u` | Custom UID (`>= 1000`) | `useradd -u 1050 alice` |

```bash
useradd -g <Group> -G <SecGroup> -d <HomeDir> -s /bin/bash -u 1050 <UserName>
```

---

## Modifying & Deleting Users (`usermod` / `userdel`)

```bash
usermod -g <GroupName> <UserName>           # Change primary group
usermod -G <GroupName> <UserName>           # Change secondary groups
usermod -m -d /new/home <UserName>          # Move home directory & copy data
usermod -s /bin/zsh <UserName>              # Change shell
usermod -u 1055 <UserName>                  # Change UID
usermod -c "Comment" <UserName>             # Add comment/GECOS
usermod -L <UserName>                       # Lock user password
usermod -U <UserName>                       # Unlock user password
usermod -l <NewName> <OldName>              # Rename login username

userdel <username>                          # Delete user (keep home dir)
userdel -r <username>                       # Delete user AND home directory
```
