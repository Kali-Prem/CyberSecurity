# Windows Service: FTP (IIS)

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/_IjCE1GHc5)

---

## What is FTP?
**FTP (File Transfer Protocol)** is a standard TCP-based network protocol for uploading and downloading files between a client and a server.

### Connection Channels
- **Control Connection:** TCP Port `21` (commands & responses, uses TCP 3-way handshake).
- **Data Connection:** TCP Port `20` (actual file transfer).

### Login Types
1. **Anonymous Login:** Username `anonymous`, email as password (usually download-only).
2. **User-Based Login:** Requires valid username and password; access depends on permissions.

### Key Terminology
| Term | Meaning |
| :--- | :--- |
| **Download (`GET`)** | Copy a file from FTP server to local machine |
| **Upload (`PUT`)** | Copy a file to FTP server from local machine |
| **FTP Site** | Address starting with `ftp://<ftpserverip>/` |
| **Anonymous FTP** | Access without a user account |

---

## Setting Up FTP Server on Windows Server (IIS)

1. **Install FTP Server Feature:**
   - Open **Server Manager** → **Add Roles and Features**.
   - Under **Web Server (IIS)**, enable **FTP Server**.
2. **Configure FTP Site via IIS:**
   - Press `Win + R`, run `inetmgr` to open **IIS Manager**.
   - Right-click your server name → **Add FTP Site**.
   - Set site name, physical path, and select the server IP address.
   - Enable **Anonymous Authentication** (or Basic Authentication).
   - Assign **Read / Write** permissions and finish.
3. **Access the FTP Server:**
   - CLI: `ftp <hostname_or_ip>`
   - Browser / Explorer / FileZilla / WinSCP: `ftp://<ftp_ip_address>`
