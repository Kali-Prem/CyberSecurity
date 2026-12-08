# SNMP Enumeration

> **Category:** Ethical Hacking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/2PLWBnAXc1?mode=page)

---

## Overview
**SNMP (Simple Network Management Protocol)** is used to monitor and manage routers, switches, servers, and printers. Misconfigured SNMP exposes OS details, network interfaces, running processes, installed software, user accounts, and routing tables.

### Ports & Community Strings
- **Ports:** `UDP 161` (SNMP queries), `UDP 162` (SNMP traps).
- **Community Strings:** `public` (read-only), `private` (read-write — high risk if exposed).
- **Components:** **SNMP Manager** (NMS: Zabbix, Nagios, SolarWinds), **SNMP Agent**, **MIB** (Management Information Base, indexed by **OIDs**).
- **Operations:** `GET`, `GETNEXT`, `GETBULK`, `SET`, `TRAP`, `INFORM`.

### SNMP Versions
| Version | Security |
| :--- | :--- |
| **SNMPv1 / v2c** | Plaintext community strings; no encryption or strong auth |
| **SNMPv3** | Encrypted & authenticated (User-Based Security Model — recommended) |

---

## Enumeration Tools & Commands

### `snmpwalk`
```bash
sudo apt install snmp -y
snmpwalk -v2c -c public 192.168.1.1                             # Full system walk
snmpwalk -v2c -c public 192.168.1.1 1.3.6.1.2.1.25.4.2.1.2      # Running processes
snmpwalk -v2c -c public 192.168.1.1 hrSWInstalledName           # Installed software
snmpwalk -v2c -c public 192.168.1.1 hrMemorySize                # System RAM
```

### `onesixtyone`, `snmp-check` & `nmap`
```bash
onesixtyone -c common-strings.txt 192.168.1.1                   # Brute-force community strings
snmp-check -t 192.168.1.1 -c public                             # Formatted SNMP enum
nmap -sU -p 161 --script=snmp-info 192.168.1.1
nmap -sU -p 161 --script=snmp-sysdescr 192.168.1.1
nmap -sU -p 161 --script=snmp-processes 192.168.1.1
```

---

## Countermeasures
1. Disable SNMP if unused (`systemctl stop snmpd && systemctl disable snmpd` / disable `SNMP Service` in Windows `services.msc`).
2. Replace default `public`/`private` community strings with complex random strings.
3. Restrict UDP `161/162` to trusted management IPs:
   ```bash
   sudo iptables -A INPUT -p udp --dport 161 -s <trusted_IP> -j ACCEPT
   sudo iptables -A INPUT -p udp --dport 161 -j DROP
   ```
4. Upgrade to **SNMPv3** with authentication & encryption (`authPriv`):
   ```bash
   snmpwalk -v3 -u admin -l authPriv -a SHA -A mypassword -x AES -X myencryptpass 192.168.1.1
   ```
