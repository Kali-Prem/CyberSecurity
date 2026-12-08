# NetBIOS Enumeration

> **Category:** Ethical Hacking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/F-t2rDGit-?mode=page)

---

## Overview
**NetBIOS** (Network Basic Input/Output System) is a legacy Windows networking protocol used for name resolution and resource sharing on LANs.
- **Ports:** `UDP 137` (Name Service), `UDP 138` (Datagram), `TCP 139` (Session Service).
- **Information Exposed:** Hostnames, shared folders/printers, logged-in users, domain/workgroup names.

---

## Enumeration Commands

### 1. Windows (`nbtstat` & `net view`)
```cmd
nbtstat -n                          :: Local NetBIOS name table
nbtstat -A <IP_Address>             :: Remote NetBIOS names by IP
nbtstat -a <Computer_Name>          :: Remote NetBIOS table by hostname
nbtstat -S                          :: Active NetBIOS sessions

net view                            :: List computers in current workgroup
net view \\192.168.1.10             :: List shared resources on host
net view \\Server01 /ALL            :: Show all shares (including hidden $)
net view /domain                    :: List available domains
net view /domain:example.com        :: List shares in specific domain
```

### 2. Linux (`nbtscan`, `enum4linux`, `nmap`)
```bash
nbtscan -r 192.168.1.0/24                               # Scan subnet for NetBIOS names
enum4linux -U 192.168.1.100                             # List users
enum4linux -S 192.168.1.100                             # List shares
enum4linux -G 192.168.1.100                             # List groups
nmap -sU --script nbstat.nse -p137 192.168.1.0/24       # Nmap NetBIOS script scan
```

---

## Countermeasures
1. Disable **NetBIOS over TCP/IP** in network adapter settings.
2. Block ports `137/UDP`, `138/UDP`, `139/TCP`, and `445/TCP` at the firewall.
3. Disable **SMBv1** via PowerShell:
   ```powershell
   Set-SmbServerConfiguration -EnableSMB1Protocol $false -Force
   ```
4. Enforce strong authentication and disable anonymous share access.
