# Windows Service: HTTP (IIS Web Server)

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/_ks0_LYK_t)

---

## What is HTTP?
**HTTP (HyperText Transfer Protocol)** is the foundation of web communication, transferring hypertext (HTML pages) between a client browser and a web server.

### HTTP vs HTTPS
| Feature | HTTP | HTTPS |
| :--- | :--- | :--- |
| **Security** | Unencrypted (plaintext) | Encrypted via SSL/TLS |
| **Port** | `80` | `443` |
| **Use Case** | Non-sensitive public data | Sensitive data (logins, payments) |

### Common HTTP Methods
| Method | Description |
| :--- | :--- |
| `GET` | Requests data from a server |
| `POST` | Submits data to a server |
| `PUT` | Updates data on the server |
| `DELETE` | Removes data from the server |
| `HEAD` | Requests headers only (no response body) |

---

## Installing & Configuring IIS on Windows Server

### 1. Install Web Server (IIS)
1. Open **Server Manager** → **Add Roles and Features**.
2. Choose **Role-based or feature-based installation** → select local server.
3. Under **Server Roles**, check **Web Server (IIS)** → **Add Features**.
4. Keep default **Role Services** (**Web Server**) → **Install** → **Finish**.

### 2. Create & Host a Website in IIS
1. Open IIS Manager: **Server Manager → Tools → IIS Manager** (or `Win + R` → `inetmgr`).
2. Expand server name → right-click **Sites** → **Add Website**.
3. Configure:
   - **Site Name:** e.g., `web1`
   - **Physical Path:** e.g., `C:\inetpub\wwwroot\web1`
   - **Binding:** Type `http`, IP Address (server IP), Port `80` (or `443` for HTTPS).
4. Test in browser: `http://<server-ip-address>`

### Hosting a Second Site on the Same IP
- Repeat **Add Website** with a different **Port** (e.g., `81`) and access via `http://<server-ip-address>:81`.
