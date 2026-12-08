# Windows Service: DHCP

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/ObGu73w55E)

---

## Overview
**DHCP (Dynamic Host Configuration Protocol)** automatically assigns IP addresses, subnet masks, default gateways, and DNS servers to client devices.

### DORA Process
| Step | Direction | Description |
| :--- | :--- | :--- |
| **1. Discover** | Client → Server | Broadcast to locate DHCP servers (`0.0.0.0:68` → `255.255.255.255:67`) |
| **2. Offer** | Server → Client | Server offers an available IP configuration |
| **3. Request** | Client → Server | Client requests the offered IP |
| **4. Acknowledge** | Server → Client | Server confirms and leases the IP |

---

## Installing & Configuring DHCP on Windows Server

### 1. Installation
1. **Server Manager** → **Add Roles and Features** → **Role-based installation**.
2. Select local server → under **Server Roles**, check **DHCP Server** → **Add Features**.
3. Click **Next** → **Install**.

### 2. Scope Configuration
1. Open DHCP Management: **Server Manager → Tools → DHCP** (or `Win + R` → `dhcpmgmt.msc`).
2. Expand server name → right-click **IPv4** → **New Scope**.
3. Complete the **New Scope Wizard**:
   - **Scope Name:** e.g., `OfficeLAN`
   - **IP Address Range:** e.g., `192.168.29.2` to `192.168.29.254` (Subnet Length `/24`)
   - **Exclusions:** e.g., `192.168.29.20` to `192.168.29.25`
   - **Lease Duration:** `8 days` (default; max `999 days`)
   - **DHCP Options (Configure now):**
     - Router (Default Gateway): e.g., `192.168.29.1`
     - DNS Server IP
     - WINS Server (optional)
   - **Activate Scope** → Finish.
