# DHCP (Dynamic Host Configuration Protocol)

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/rjq-7JboX0)

---

## What is DHCP?
**DHCP** enables **automatic TCP/IP configuration** for network hosts, simplifying IP management and reducing manual errors.

- **Automatically assigns:** IP Address, Subnet Mask, Default Gateway, DNS Server, Lease Duration.
- **Transport:** **UDP** — **Port 67** (DHCP Server) and **Port 68** (DHCP Client).

### Advantages
- Minimizes manual configuration and human errors.
- Centralizes and automates IP address management.

---

## DHCP Operation – DORA Process

| Step | Message | Description |
| :---: | :--- | :--- |
| **1** | **DISCOVER** | Client broadcasts to locate available DHCP servers |
| **2** | **OFFER** | Server unicasts an IP configuration offer |
| **3** | **REQUEST** | Client requests the offered configuration |
| **4** | **ACKNOWLEDGEMENT** | Server confirms and leases the IP configuration |

### Additional DHCP Messages
- **`DHCPDECLINE`** – Client rejects an offer (e.g., IP address conflict).
- **`DHCPNACK`** – Server invalidates an offer (e.g., late reply or invalid request).

### DHCP Discover Packet Details
- **Source IP:** `0.0.0.0` | **Destination IP:** `255.255.255.255`
- **Source MAC:** Client MAC (`1A-2B-3C-4D-5E-6F`) | **Destination MAC:** `FF-FF-FF-FF-FF-FF`
- **Source Port:** `68` | **Destination Port:** `67`

---

## Cisco Router DHCP Configuration

**Example Requirements:**
- Pool Name: `Cisco` | Network: `192.168.2.0/24`
- Default Gateway: `192.168.2.254` | DNS Server: `192.168.2.253`
- Excluded Range: `192.168.2.2` – `192.168.2.10`

```ios
Router(config)# ip dhcp pool Cisco
Router(dhcp-config)# network 192.168.2.0 255.255.255.0
Router(dhcp-config)# domain-name Cisco.com
Router(dhcp-config)# default-router 192.168.2.254
Router(dhcp-config)# dns-server 192.168.2.253
Router(dhcp-config)# exit
Router(config)# ip dhcp excluded-address 192.168.2.2 192.168.2.10
```

### Verification Commands

```ios
Router# show ip dhcp binding   ! View assigned IP-to-MAC bindings
Router# show ip dhcp pool      ! View DHCP pool utilization
```
