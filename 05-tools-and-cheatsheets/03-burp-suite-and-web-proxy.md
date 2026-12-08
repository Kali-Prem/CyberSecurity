# Burp Suite & Web Proxy Cheatsheet

> **Category:** Tools & Cheatsheets  
> **Use Case:** Intercepting HTTP/HTTPS traffic, modifying requests, fuzzing, and web vulnerability testing

---

## Quick Setup
1. **Listener:** `Proxy → Proxy Settings` (default `127.0.0.1:8080`).
2. **Browser:** Point browser proxy (or FoxyProxy extension) to `127.0.0.1:8080`.
3. **HTTPS Interception:** Visit `http://burpsuite` → download CA certificate → import into browser **Authorities** trust store.

---

## Core Tabs & Workflow

| Tab | Shortcut | Purpose |
| :--- | :--- | :--- |
| **Proxy → Intercept** | `Ctrl + F` (Forward) | Pause, inspect, and modify live HTTP requests/responses |
| **Proxy → HTTP History** | — | Review all captured requests; filter by status/MIME/scope |
| **Repeater** | `Ctrl + R` (Send), `Ctrl + Space` (Go) | Manually tweak parameters/headers and resend requests |
| **Intruder** | `Ctrl + I` | Automated fuzzing/brute-forcing (`Sniper`, `Battering ram`, `Pitchfork`, `Cluster bomb`) |
| **Decoder** | `Ctrl + Shift + D` | URL, Base64, HTML, Hex encode/decode and hashing |
| **Comparer** | — | Diff two HTTP responses (e.g., valid vs invalid login) |

---

## Best Practices
- Always set **Target → Scope** (`Add to scope`) and enable **Show only in-scope items** to avoid noise.
- Use **Repeater** for testing SQLi, IDOR, XSS, CSRF, and auth bypasses.
