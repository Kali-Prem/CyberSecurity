# Network Devices

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/-O3ar76WLm?mode=page)

---

## Network Hardware Components

Network hardware components are physical devices used to establish, maintain, and operate a computer network.

### 1. Network Interface Card (NIC)
- A hardware component that allows a computer or device to connect to a network.
- Each NIC has a unique **MAC (Media Access Control)** address for device identification.
- **Types:**
  - **Wired NIC** – Uses an Ethernet port for wired connections.
  - **Wireless NIC** – Uses Wi-Fi for wireless connectivity.

### 2. Transmission Media
The medium through which data is transmitted in a network:
- **Wired Media:**
  - **Unshielded Twisted Pair (UTP)** – Commonly used in LANs, flexible and cost-effective.
  - **Shielded Twisted Pair (STP)** – Reduces electromagnetic interference, used in industrial environments.
  - **Coaxial Cable** – Used in cable television and older Ethernet networks.
  - **Fiber Optic Cable** – Uses light signals for high-speed, long-distance communication.
- **Wireless Media:**
  - **Radio Waves** – Used in Wi-Fi and mobile communication.
  - **Microwaves** – Used in satellite communication.
  - **Infrared** – Used in short-range communication such as remote controls.

### 3. Networking Devices

1. **Router**
   - **Layer 3** device (WAN connectivity device).
   - Interconnectivity device used to forward data packets from one network to another network.
   - Intelligent device: maintains a **Routing Table** for best-path selection.
   - Understands **IP addresses** and forwards packets based on source and destination IP.

2. **Switch**
   - **Layer 2** device; connects multiple devices within a LAN.
   - Also known as an **Intelligent Hub** (updated version of bridge with superior throughput and higher port density).
   - Forwards data frames based on **MAC address** and maintains a **MAC table** in an in-built **ASIC (Application Specific Integrated Circuit)** chip.
   - Routes data only to the intended recipient, improving network efficiency.

3. **Hub**
   - Basic networking device working at the **Physical Layer (Layer 1)**.
   - Forwards data to all connected devices; less efficient than a switch due to data collisions.

4. **Modem**
   - Converts digital data from a computer into an analog signal for transmission over telephone lines and vice versa (DSL, fiber, or cable networks).

5. **Gateway**
   - Connects two different networks that use different protocols; acts as a translator between communication formats.

6. **Firewall**
   - Protects networks by filtering traffic and blocking unauthorized access (hardware-based or software-based).

7. **Repeater**
   - Amplifies and retransmits signals to extend the range of a network.

8. **Bridge**
   - Connects two or more LANs, allowing them to function as a single network; reduces traffic and improves performance.

### 4. Servers
Computers that provide resources, services, and data to other devices in a network:
- **File Server** – Stores and manages files.
- **Web Server** – Hosts websites.
- **Database Server** – Stores and retrieves data for applications.
- **Mail Server** – Handles email communications.

---

## Software Components
1. **NOS (Network Operating System):** Specialized OS to manage network resources (e.g., Windows Server, Linux, Cisco IOS).
2. **Network Adapter Drivers:** Allows the OS to communicate with network hardware (Ethernet/Wi-Fi adapters).
3. **Logical Address (IP/IPX):** Unique identifier assigned to a device (IPv4/IPv6; IPX was used in older Novell NetWare networks).
4. **Protocols:** Rules governing data exchange (TCP/IP, UDP, HTTP, FTP, SMTP).
5. **Services:** Background processes providing network functionality (DHCP, DNS, SMB).
6. **Browsers:** Applications for accessing web content (Chrome, Firefox, Edge).
