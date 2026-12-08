# Network Protocols and Ports

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/PbAgnftqPJ?mode=page)

---

## Network Communication Protocols
Formalized sets of rules that govern data transmission across networks, ensuring structured encoding, conversion, and delivery between nodes.

### Classification of Network Protocols
- **Routing Protocols:** Dynamically determine the optimal path within a network topology (RIP, IGRP, EIGRP, OSPF, BGP).
- **Routed Protocols:** Facilitate packet transmission based on predetermined routes (IP, IPX, ICMP, FTP, UDP).

### Categorization Based on Ownership
1. **Proprietary Protocols:** Work exclusively within specific vendor ecosystems:
   - Novell NetWare: `IPX/SPX`
   - Macintosh: `AppleTalk`
   - Cisco Routers: `IGRP`, `EIGRP`
   - Microsoft / IBM: `NetBEUI`
2. **Universal Protocols:** Cross-platform compatible (e.g., **TCP/IP**, standardized with 65,536 ports).

---

## Application Layer Protocols & Ports

| Protocol | Full Name | Port(s) | Transport | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **FTP** | File Transfer Protocol | `20, 21` | TCP | Bidirectional file transfer |
| **SSH** | Secure Shell | `22` | TCP | Encrypted remote CLI access |
| **Telnet** | Teletype Network | `23` | TCP | Unencrypted plaintext remote CLI |
| **SMTP** | Simple Mail Transfer Protocol | `25` | TCP | Email transmission |
| **DNS** | Domain Name System | `53` | TCP/UDP | Resolves domain names ↔ IPs |
| **DHCP** | Dynamic Host Configuration Protocol | `67` (Server), `68` (Client) | UDP | Automates TCP/IP config |
| **TFTP** | Trivial FTP | `69` | UDP | Lightweight FTP; no auth/encryption |
| **HTTP** | HyperText Transfer Protocol | `80` | TCP | Unencrypted web traffic |
| **POP2 / POP3** | Post Office Protocol | `109` / `110` | TCP | Retrieves stored emails |
| **IMAP** | Internet Message Access Protocol | `143` | TCP | Multi-device email access |
| **SNMP** | Simple Network Management Protocol | `161` | UDP | Network monitoring & management |
| **HTTPS** | HTTP Secure | `443` | TCP | HTTP encrypted with TLS |
| **RDP** | Remote Desktop Protocol | `3389` | TCP/UDP | Encrypted remote GUI access |

---

## Network Layer Protocols
- **IP (Internet Protocol):** Global logical addressing; connectionless without built-in error correction (Protocol `0`).
- **ICMP (Internet Control Message Protocol):** Error reporting & diagnostics (`ping`, `traceroute`) (Protocol `1`).
- **IGMP (Internet Group Management Protocol):** Multicast group membership using Class D IPs (Protocol `2`).
- **ARP (Address Resolution Protocol):** Resolves logical IP → physical MAC (`arp -a`).
- **RARP (Reverse ARP):** Resolves known MAC → IP (used in diskless workstations).

---

## Ports in Networking
A **port** is a logical communication endpoint defined by IANA to differentiate services running on a host.

### Port Ranges
1. **Well-Known Ports (`0–1023`):** System services (FTP 21, SSH 22, Telnet 23, SMTP 25, DNS 53, HTTP 80, HTTPS 443).
2. **Registered Ports (`1024–49151`):** Vendor/application-specific (MSSQL 1433, MySQL 3306, Alt HTTP 8080).
3. **Dynamic / Private Ports (`49152–65535`):** Ephemeral client-side connections.

### Reference
- [IANA Service Name and Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?&page=1)
