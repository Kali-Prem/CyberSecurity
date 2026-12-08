# Addressing - IPv4

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/J3FS_9Zaav?mode=page)

---

## Addressing in Computer Networks
There are two main types of addresses: **Physical Address (MAC Address)** and **Logical Address (IP Address)**.

### 1. Physical Address (MAC Address)
- **Definition:** A unique identifier assigned to a Network Interface Card (NIC) for communication within a local network (Layer 2 / Data Link Layer).
- **Characteristics:**
  - Also called **Hardware Address**; fixed and assigned by the manufacturer.
  - 48-bit hexadecimal address, written in six pairs separated by colons (`:`) or hyphens (`-`).
- **Examples:**
  - Standard format: `4C:CC:6A:42:79:25` or `4C-CC-6A-42-79-25`
  - Broadcast MAC address: `FF:FF:FF:FF:FF:FF`
- **Usage:** Used by switches to forward frames within a LAN.

### 2. Logical Address (IP Address)
- **Definition:** An address assigned to a device to enable communication across different networks (Layer 3 / Network Layer).
- **Management:** Developed by **IANA** and managed by **RIRs** (Regional Internet Registries).
- **Characteristics:**
  - Can change based on network configuration (static or via DHCP).
  - Consists of two main parts: **Network Part** and **Host Part**.
- **Versions:**
  - **IPv4:** 32-bit dotted decimal (`192.168.1.100`), range `0.0.0.0` – `255.255.255.255`.
  - **IPv6:** 128-bit colon-separated hexadecimal (`2001:0db8:85a3:0000:0000:8a2e:0370:7334`).

### MAC Address vs IP Address

| Feature | MAC Address | IP Address |
| :--- | :--- | :--- |
| **Definition** | Unique hardware address of a device | Logical address assigned to a device |
| **Layer** | Data Link Layer (Layer 2) | Network Layer (Layer 3) |
| **Format** | 48-bit hexadecimal | IPv4: 32-bit, IPv6: 128-bit |
| **Example** | `4C:CC:6A:42:79:25` | IPv4: `192.168.1.100` / IPv6: `2001:db8::1` |
| **Scope** | Works within LAN | Works across LAN and WAN |
| **Assignment** | Fixed, assigned by manufacturer | Can change, assigned by admin/DHCP |
| **Usage** | Identifies devices in a LAN | Used for routing packets between networks |

---

## IPv4 Address Classes

| Class | Range | Default Subnet Mask | Usage |
| :--- | :--- | :--- | :--- |
| **A** | `1.0.0.0` – `127.255.255.255` | `255.0.0.0` | Large networks |
| **B** | `128.0.0.0` – `191.255.255.255` | `255.255.0.0` | Medium networks |
| **C** | `192.0.0.0` – `223.255.255.255` | `255.255.255.0` | Small networks |
| **D** | `224.0.0.0` – `239.255.255.255` | `-` | Multicasting |
| **E** | `240.0.0.0` – `255.255.255.255` | `-` | Experimental |

---

## IPv4 Address Types

| IP Address Type | Class | Range / Example | Usage |
| :--- | :--- | :--- | :--- |
| **Unicast** | A, B, C | `192.168.1.100` | One-to-one communication |
| **Multicast** | D | `224.0.0.1` (`224.0.0.0`–`239.255.255.255`) | One-to-many communication (OSPF, streaming) |
| **Broadcast** | A, B, C | `192.168.1.255` | One-to-all within local network (ARP, DHCP) |
| **Private** | A, B, C | `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | Internal LANs (requires NAT for Internet) |
| **Public** | A, B, C | `102.56.78.90` | Internet-facing devices |
| **Network** | A, B, C | `192.168.1.0` | Identifies a network (not assignable to hosts) |
| **Loopback** | A | `127.0.0.1` (`127.0.0.0`–`127.255.255.255`) | Self-testing and diagnostics |
| **APIPA** | B | `169.254.0.0`–`169.254.255.255` | Automatic IP when DHCP fails |
| **Reserved** | E | `240.0.0.0`–`255.255.255.255` | Experimental / research use |

---

## Detailed Class Breakdown

### Class A (`1.0.0.0` – `127.255.255.255`)
- **Structure:** `N.H.H.H` (8 Network bits, 24 Host bits) | **Default Mask:** `255.0.0.0` (`/8`)
- **Networks:** `126` (excluding `0.0.0.0` and `127.x.x.x`) | **Usable Hosts/Network:** `16,777,214` (`2^24 - 2`)
- **Special Ranges:**
  - `0.0.0.0` — Default routes
  - `10.0.0.0 – 10.255.255.255` — Private IP range
  - `127.0.0.0 – 127.255.255.255` — Loopback testing

### Class B (`128.0.0.0` – `191.255.255.255`)
- **Structure:** `N.N.H.H` (16 Network bits, 16 Host bits) | **Default Mask:** `255.255.0.0` (`/16`)
- **Networks:** `16,384` | **Usable Hosts/Network:** `65,534` (`2^16 - 2`)
- **Special Ranges:**
  - `172.16.0.0 – 172.31.255.255` — Private IP range
  - `169.254.0.0 – 169.254.255.255` — APIPA (DHCP failure fallback)

### Class C (`192.0.0.0` – `223.255.255.255`)
- **Structure:** `N.N.N.H` (24 Network bits, 8 Host bits) | **Default Mask:** `255.255.255.0` (`/24`)
- **Networks:** `2,097,152` | **Usable Hosts/Network:** `254` (`2^8 - 2`)
- **Special Range:**
  - `192.168.0.0 – 192.168.255.255` — Private IP range

### Class D (`224.0.0.0` – `239.255.255.255`)
- Reserved for **Multicast** (`268,435,456` addresses); no subnetting or host assignment.
- `224.0.0.0 – 224.0.0.255`: Local Network Control (OSPF, RIP, EIGRP, VRRP)
- `224.0.1.0 – 224.0.1.255`: Internetwork Control (NTP)
- `232.0.0.0 – 232.255.255.255`: Source-Specific Multicast (SSM)
- `233.0.0.0 – 233.255.255.255`: GLOP addressing
- `239.0.0.0 – 239.255.255.255`: Private Multicast

### Class E (`240.0.0.0` – `255.255.255.255`)
- Reserved for **Experimental & Research** use; not routable on the Internet and not assignable to hosts.
