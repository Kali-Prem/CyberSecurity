# Addressing - IPv6

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/jJ8BsQoIpz?mode=page)

---

## Internet Protocol Version 6 (IPv6)

IPv6 is the modern version of Internet Protocol addressing designed to replace IPv4, developed by the **Internet Engineering Task Force (IETF)**.

- **Length:** 128-bit binary number represented in **Hexadecimal** format.
- **Structure:** Divided into **8 sections** (segments), each containing **16 bits**, written in colon-hex notation.
- **Address Space:** $3.4 \times 10^{38}$ (~340 trillion trillion trillion addresses).
- **Example:** `2001:0000:3238:DFE1:0063:0000:0000:FEFB`

### Rules for Compressing IPv6 Addresses
1. Replace consecutive all-zero 16-bit sections with `::` (can only be used once per address):  
   `2001:0000:3238:DFE1:0063::FEFB`
2. Remove leading zeros in each 16-bit section:  
   `2001:0000:3238:DFE1:63::FEFB`
3. Remove remaining all-zero sections if adjacent to `::` (or shorten `0000` to `0`):  
   `2001:0:3238:DFE1:63::FEFB`

### Advantages of IPv6
- Massive address space (no dependency on NAT).
- No concept of Broadcast (uses Multicast instead).
- Stateless Address Autoconfiguration (SLAAC) support.

### IPv6 Address Structure
- **Network Prefix (First 64 bits):** Defines the network and subnet.
- **Interface Identifier (Last 64 bits):** Uniquely identifies a device within the network.

---

## Classification of IPv6

### 1. Unicast (One-to-One Communication)

1. **Global Unicast** (`2000::/3`)
   - Equivalent to Public IP addresses; assigned by IANA.
   - Structure: `48-bit Global Routing Prefix | 16-bit Subnet ID | 64-bit Interface ID`
   - *Example:* `2001:0db8:85a3:0000:0000:8a2e:0370:7334`
   - *Real-World Examples:* Google Public DNS `2001:4860:4860::8888`, Cloudflare Public DNS `2606:4700:4700::1111`

2. **Unique Local Address (ULA)** (`FC00::/7` / `FD00::/8`)
   - Equivalent to Private IP addresses; not globally routable (used in corporate, home, and VPN networks).
   - *Example:* `FD12:3456:789A:1::1` (`FD` = ULA prefix, `12:3456:789A` = 40-bit Global ID, `1` = 16-bit Subnet ID, `::1` = 64-bit Interface ID).

3. **Link-Local Address (LLA)** (`FE80::/10`)
   - Automatically assigned to every IPv6-enabled interface (similar to APIPA).
   - Valid only within the local link; not routable beyond that link.
   - *Example:* `FE80::1a2b:3c4d:5e6f:7g8h%eth0` (`%eth0` is the zone index).
   - Used for auto-configuration, Neighbor Discovery Protocol (NDP), and OSPFv3.

### 2. Multicast (One-to-Many Communication)
Starts with `FF00::/8` (replaces Class D / broadcast in IPv4).
- `FF02::1` — All Nodes on Local-Link
- `FF02::2` — All Routers on Local-Link
- `FF02::1:2` — All DHCPv6 Clients and Servers
- `FF02::5` / `FF02::6` — OSPFv3 Routers / Designated Routers
- *Usage:* Video Streaming & IPTV, OSPFv3, RIPng, EIGRPv6, NDP.

### 3. Anycast (One-to-One-of-Many Communication)
Multiple interfaces/servers share the same Anycast address; routers forward packets to the **nearest** instance in network topology.
- *Examples:* Google DNS `2001:4860:4860::8888`, Cloudflare DNS `2606:4700:4700::1111`, IPv6 Router Anycast `FE80::1`.
- *Use Cases:* DNS services, CDNs, DDoS mitigation, Load balancing.
