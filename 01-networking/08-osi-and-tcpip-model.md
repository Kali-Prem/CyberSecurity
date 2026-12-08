# OSI & TCP/IP Models

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/_m9rBgtOnv?mode=page)

---

## OSI Model (Open Systems Interconnection)
Conceptual 7-layer framework developed by the **International Organization for Standardization (ISO)**.

### Layers Overview

| Layer | Name | Data Unit (PDU) | Key Protocols / Standards | Devices |
| :---: | :--- | :--- | :--- | :--- |
| **7** | **Application** | Data (APDU) | HTTP, HTTPS, FTP, SSH, Telnet, SMTP, DNS, DHCP, TFTP, POP, IMAP, SNMP, NFS | Host / Gateway |
| **6** | **Presentation** | Data (PPDU) | Encryption, Compression, Translation (JPEG, GIF, EXE, DOC, XLS) | Host |
| **5** | **Session** | Data (SPDU) | Session setup/management/termination, NetBIOS | Host |
| **4** | **Transport** | Segments | TCP (reliable, connection-oriented), UDP (unreliable, connectionless), SCTP | Host / Firewall |
| **3** | **Network** | Packets | IP, ICMP, IGMP, ARP, RARP, RIP, IGRP, EIGRP, OSPF, BGP | Router, L3 Switch |
| **2** | **Data Link** | Frames | MAC addressing, HDLC, PPP, PPTP, L2TP, PPPoE | Switch, Bridge |
| **1** | **Physical** | Bits | Raw bitstream (`10101010`), voltage levels, cables, connectors | Hub, Repeater, Amplifier |

### Transport Layer: TCP vs UDP
- **TCP (Transmission Control Protocol):** Reliable, connection-oriented; uses acknowledgments, retransmission, sequencing, and error detection/correction.
- **UDP (User Datagram Protocol):** Unreliable, connectionless; no acknowledgments or retransmission; error detection only.

---

## TCP/IP Model
Practical 4-layer framework developed by **DARPA** that serves as the foundation of the modern Internet.

1. **Application Layer** (OSI Layers 5, 6, 7): HTTP, FTP, SMTP, DNS, SNMP
2. **Transport Layer** (OSI Layer 4): TCP, UDP
3. **Internet Layer** (OSI Layer 3): IP, ICMP, ARP, RARP
4. **Network Access Layer** (OSI Layers 1, 2): Ethernet, Wi-Fi, MAC, PPP

### OSI vs TCP/IP

| OSI Model | TCP/IP Model |
| :--- | :--- |
| 7 Layers | 4 Layers |
| Conceptual Model | Practical Model |
| Developed by ISO | Developed by DARPA |
| Separate Session & Presentation layers | Combined into the Application layer |
