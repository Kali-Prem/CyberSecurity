# Linux Remote Access (SSH & Telnet)

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/h0JzmTmX8c?mode=page)

---

## Telnet vs SSH

| Feature | Telnet | SSH (Secure Shell) |
| :--- | :--- | :--- |
| **Port** | `23` | `22` |
| **Encryption** | None (plaintext — insecure) | Encrypted (recommended) |
| **Package** | `telnet`, `telnet-server` | `openssh-server` |

---

## 1. Telnet Setup & Usage (Lab Only)

```bash
# Server setup
yum install -y telnet telnet-server
systemctl start telnet.socket
systemctl enable telnet.socket
systemctl stop firewalld
setenforce 0

# Client connect / exit
telnet <server-ip>
# Type 'quit' to exit
```

---

## 2. SSH Setup & Usage (Recommended)

```bash
# Server setup
yum install -y openssh-server
systemctl start sshd
systemctl enable sshd
systemctl status sshd

# Client connect / exit
ssh <username>@<server-ip>
# Type 'exit' to close session
```
