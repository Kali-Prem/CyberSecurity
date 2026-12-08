# Subnetting

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/RgDd3DT8rw?mode=page)

---

## What is Subnetting?
Subnetting is the process of dividing a large network into smaller, more manageable subnetworks (**subnets**).

### Why Use Subnetting?
1. **Efficient IP Address Allocation** – Prevents wastage of IP addresses.
2. **Improves Network Performance** – Reduces congestion by limiting broadcast domains.
3. **Enhances Security** – Segments networks to isolate sensitive data.
4. **Simplifies Network Management** – Makes troubleshooting and administration easier.

---

## How Subnetting Works
Subnetting borrows bits from the **host portion** of an IP address to create additional **network bits**.

- **Example:** `192.168.1.0/24` (`255.255.255.0`) → borrowing 1 bit gives `/25` (`255.255.255.128`), creating two subnets:
  1. `192.168.1.0 – 192.168.1.127` (**126 usable IPs**: `.1` to `.126`)
  2. `192.168.1.128 – 192.168.1.255` (**126 usable IPs**: `.129` to `.254`)

### Subnet Mask & CIDR Notation
- **CIDR (Classless Inter-Domain Routing):** Specifies the number of bits allocated to the network portion (e.g., `/24` = `255.255.255.0`).
- **Example (`/26` on `192.168.10.0`):** Subnet mask `255.255.255.192` → Block size = `64`, Usable hosts = `62` per subnet, Total subnets = `4`.

---

## Real-World Example
- **Scenario:** Main office needs 100 IPs; Branch office needs 50 IPs from `192.168.1.0/24`.
- **Main Office:** Needs 100 usable IPs → `/25` (`255.255.255.128`, 126 usable).
- **Branch Office:** Needs 50 usable IPs → `/26` (`255.255.255.192`, 62 usable).

| Subnet | Network Address | Broadcast Address | Usable IPs |
| :--- | :--- | :--- | :--- |
| **Main Office** | `192.168.1.0/25` | `192.168.1.127` | `192.168.1.1 – 192.168.1.126` |
| **Branch Office** | `192.168.1.128/26` | `192.168.1.191` | `192.168.1.129 – 192.168.1.190` |

---

## Subnetting Cheatsheet

| Group Size | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Subnet Octet** | 128 | 192 | 224 | 240 | 248 | 252 | 254 | 255 |
| **4th Octet CIDR** | `/25` | `/26` | `/27` | `/28` | `/29` | `/30` | `/31` | `/32` |
| **3rd Octet CIDR** | `/17` | `/18` | `/19` | `/20` | `/21` | `/22` | `/23` | `/24` |
| **2nd Octet CIDR** | `/9` | `/10` | `/11` | `/12` | `/13` | `/14` | `/15` | `/16` |
| **1st Octet CIDR** | `/1` | `/2` | `/3` | `/4` | `/5` | `/6` | `/7` | `/8` |
