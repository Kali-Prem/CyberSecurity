# Windows Service: DNS (Domain Name System)

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/fsybSBrGxE)

---

## What is DNS?
**DNS (Domain Name System)** translates human-readable domain names (e.g., `google.com`) into IP addresses (e.g., `142.250.195.36`).

### Key Concepts
| Term | Meaning |
| :--- | :--- |
| **Domain Name** | Human-readable name (`facebook.com`) |
| **IP Address** | Numerical address (`69.63.176.13`) |
| **DNS Server** | Server storing domain name ↔ IP mappings |
| **Forward Lookup Zone** | Resolves Domain Names → IP Addresses |
| **Reverse Lookup Zone** | Resolves IP Addresses → Domain Names |

---

## Installing & Configuring DNS on Windows Server

### 1. Installation
> **Prerequisite:** Assign a **Static IP address** to the server.

1. Open **Server Manager** → **Add Roles and Features**.
2. Select **DNS Server** under **Server Roles** → **Add Features**.
3. Complete the wizard → **Install** → **Finish**.

### 2. Creating a Forward Lookup Zone (Name → IP)
1. Open DNS Manager: **Server Manager → Tools → DNS** (or `Win + R` → `dnsmgmt.msc`).
2. Right-click **Forward Lookup Zones** → **New Zone**.
3. Choose **Primary Zone** → enter **Zone Name** (e.g., `example.com`) → accept defaults → **Finish**.
4. **Add an A/AAAA Record:** Double-click the zone → right-click → **New Host (A or AAAA)** → enter Name (e.g., `www`) and IP → **Add Host**.

### 3. Creating a Reverse Lookup Zone (IP → Name)
1. Right-click **Reverse Lookup Zones** → **New Zone**.
2. Choose **Primary Zone** → **IPv4 Reverse Lookup Zone**.
3. Enter **Network ID** (first three octets, e.g., `192.168.1`) → accept defaults → **Finish**.
4. **Add a PTR Record:** Double-click the reverse zone → right-click → **New Pointer (PTR)** → enter Host IP and browse Host Name from Forward Lookup Zone → **OK**.
