# Introduction to Ethical Hacking

> **Category:** Ethical Hacking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/jjbueuCtHfcv_vmLA0Mb5?mode=page)

---

## What is Ethical Hacking?
**Ethical hacking** (penetration testing / white-hat hacking) is the **authorized** practice of bypassing system security to identify vulnerabilities, data breaches, and threats in order to improve security.

---

## Types of Ethical Hacking
1. **Network Hacking:** Identify flaws in network infrastructure (Wireshark, Nmap, Metasploit).
2. **Web Application Hacking:** Exploit web apps (SQLi, XSS, Burp Suite, OWASP ZAP).
3. **System Hacking:** Gain access and escalate privileges (password cracking, OS exploits).
4. **Social Engineering:** Manipulate people into revealing confidential info (phishing, pretexting, baiting).
5. **Wireless Network Hacking:** Crack WEP/WPA/WPA2 encryption.
6. **Cryptography Hacking:** Analyze and break weak cryptographic implementations.
7. **Mobile Hacking:** Reverse engineering and security testing of mobile OS/apps.

---

## Types of Hackers

| Type | Intent / Authorization |
| :--- | :--- |
| **White Hat** | Authorized, ethical pentesters improving security |
| **Black Hat** | Unauthorized, malicious attackers stealing data or causing damage |
| **Gray Hat** | Unauthorized access without malicious intent (often report findings) |
| **Script Kiddies** | Inexperienced users running pre-built tools without deep understanding |
| **Hacktivists** | Hack for political or social causes |
| **State-Sponsored** | Government-backed cyber espionage / cyber warfare |
| **Cybercriminals** | Financially motivated (ransomware, fraud, identity theft) |
| **Insider Threats** | Employees/contractors misusing privileged internal access |

---

## Classification of Attacks
1. **Passive Attacks:** Listen to traffic without altering data (Footprinting, Sniffing, Traffic Analysis).
2. **Active Attacks:** Disrupt or alter data/systems (DoS, MITM, SQLi, XSS, Spoofing, DNS/ARP Poisoning).
3. **Close-in Attacks:** Physical proximity (Shoulder surfing, Dumpster diving, Eavesdropping).
4. **Insider Attacks:** Committed by trusted insiders (Data theft, keyloggers, backdoors).
5. **Distribution Attacks:** Tampering with hardware/software during manufacturing or shipping.

---

## 5 Phases of Hacking
1. **Reconnaissance (Footprinting):** Gather target info (Passive vs Active).
2. **Scanning:** Discover live hosts, open ports, and vulnerabilities (Nmap).
3. **Gaining Access:** Exploit vulnerabilities to enter the system.
4. **Maintaining Access:** Persist via backdoors, rootkits, or new accounts.
5. **Covering Tracks:** Clear logs and remove evidence.

---

## CIA Triad & AAA

### CIA Triad
- **Confidentiality:** Only authorized users can access data (Encryption AES/RSA, RBAC, MFA, VPNs).
- **Integrity:** Data remains accurate and untampered (Hashing SHA-256/MD5, Digital Signatures, Git, IDS).
- **Availability:** Systems remain accessible when needed (Redundancy, Load Balancing, DRP, DDoS Protection).

### AAA Framework
- **Authentication:** Verify identity (passwords, biometrics, MFA, certificates).
- **Authorization:** Determine permissions after login (RBAC, ACLs).
- **Accounting:** Log user activity and resource usage (SIEM, **RADIUS**, **TACACS+**).

### Scope & Audit Rules
1. Obtain written **Authorization** → 2. Sign **NDA** → 3. Follow agreed **Scope** → 4. Test, analyze, and report findings.
