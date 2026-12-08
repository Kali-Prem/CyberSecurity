# Enumeration

> **Category:** Ethical Hacking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/Kf-YgCkEl2r8Jfi9Md5Nj?mode=page)

---

## What is Enumeration?
**Enumeration** is the process of actively probing a target system or network to extract detailed information such as valid usernames, network shares, services, banners, and routing/SNMP data.

---

## Services & Ports to Enumerate

| Port / Protocol | Service | What You Can Extract |
| :--- | :--- | :--- |
| **TCP 22** | SSH | Version banners, brute-force, weak keys |
| **TCP 25** | SMTP | Valid email addresses (`VRFY`, `EXPN`), mail server info |
| **TCP/UDP 53** | DNS | Zone transfers (`AXFR`), subdomains, records |
| **TCP/UDP 135** | MS RPC Endpoint Mapper | Available RPC services & endpoints |
| **UDP 137** | NetBIOS Name Service (NBNS) | Computer names, workgroups, domain details |
| **TCP 139** | NetBIOS Session Service | Shared folders, user accounts |
| **TCP/UDP 445** | SMB over TCP | Network shares, OS info, vulnerabilities (e.g., EternalBlue) |
| **UDP 161 / 162** | SNMP / SNMP Trap | System info, running processes, network configs |
| **TCP/UDP 389** | LDAP | Active Directory users, groups, OU structure |
| **UDP 500** | ISAKMP / IKE | VPN authentication & key exchange configs |
| **TCP 2049** | NFS | Exported/shared directories |

---

## Enumeration Commands by Service

```bash
# NetBIOS / SMB Enumeration
nbtscan 192.168.1.0/24
nmap --script smb-enum-shares -p 445 192.168.1.10
enum4linux -U 192.168.1.5

# SNMP Enumeration
snmpwalk -v2c -c public 192.168.1.1

# LDAP Enumeration
ldapsearch -x -H ldap://192.168.1.10 -b "dc=example,dc=com"

# NFS Enumeration
showmount -e 192.168.1.5

# SMTP Enumeration
telnet mail.example.com 25
# VRFY admin@example.com

# DNS Enumeration
dig example.com ANY
```

---

## Countermeasures
- Disable unused services (NetBIOS, SNMPv1/v2c, anonymous SMB/FTP).
- Restrict management ports with firewalls and network segmentation.
- Enforce strong authentication and monitor logs for anomalous queries.
