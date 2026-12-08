# Router Information

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/Sm8_pDJEXs)

---

## Routers – Definition
A **Router** is an interconnectivity device used to forward data packets between different networks.

### Key Characteristics
- Operates at **Layer 3 (Network Layer)** of the OSI model.
- Acts as a **WAN connectivity device**.
- Intelligent device that uses a **Routing Table** for path selection and best route determination.
- Forwards packets based on **IP address** (source & destination).
- Stores network number information in its routing table.

### Functions of a Router
- Forwards data packets from one IP network to another.
- Does **not** forward broadcast packets.
- Performs:
  - **Packet Switching** – between different subnets.
  - **Packet Filtration** – using Access Control Lists (ACLs).
  - **Address Translation** – using Network Address Translation (NAT).

### Types of Routers
1. Modular Routers
2. Non-Modular (Fixed) Routers

---

## Router Physical Ports

| Port / Button | Type | Purpose |
| :--- | :--- | :--- |
| **WAN / Internet Port** | RJ45 (Ethernet) | Connects to ISP/modem (external network traffic) |
| **LAN Ports** | RJ45 (Ethernet) | Connects internal PCs, printers, or switches |
| **Console Port** | RJ45 (older) / USB (newer) | Initial CLI configuration & troubleshooting via console cable |
| **Auxiliary (AUX) Port** | RJ45 | Out-of-band management or backup access via modem |
| **USB Ports** | USB 2.0 / 3.0 | Firmware upgrades, 4G/5G dongles, USB storage |
| **SFP Port** | SFP module slot | High-speed fiber optic connections (Enterprise/ISP) |
| **Reset Button** | Pin button | Factory reset (hold 5–10 seconds) |
| **Power Port / Switch** | DC barrel / proprietary | Power supply and power cycling |

---

## Router Memory

| Memory Type | Volatile? | Purpose |
| :--- | :---: | :--- |
| **RAM** | Yes | Runtime operations, routing tables, ARP cache, `running-config`, packet buffers |
| **NVRAM** | No | Stores `startup-config` (used during bootup) |
| **Flash** | No | Stores IOS image, backup configs, and system files |
| **ROM** | No | Contains bootstrap program, POST diagnostics, and limited recovery IOS (ROMmon) |

---

## ROMmon (ROM Monitor)
- **What is ROMmon?** Low-level operating mode stored in **ROM** (similar to BIOS for a router).
- **When does a router enter ROMmon mode?**
  1. IOS image is missing or corrupt.
  2. Configuration register is set to boot into ROMmon.
  3. Boot is manually interrupted with a break signal.
  4. Troubleshooting or password recovery is needed.
- **What can you do in ROMmon?** Load IOS manually (TFTP/USB), recover passwords, change boot settings, set configuration register.

### Key Cisco ROMmon Commands

| Command | Purpose |
| :--- | :--- |
| `dir flash:` | View files in flash |
| `boot flash:<filename>` | Boot IOS manually |
| `set` | View environment variables |
| `confreg` | Change configuration register |
| `reset` | Reboot the router |

> ⚠️ **Security Tip:** ROMmon has limited security—physical access to a router allows attackers to reset passwords or manipulate the boot process.
