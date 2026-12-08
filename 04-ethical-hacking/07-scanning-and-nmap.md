# Scanning & Network Discovery

> **Category:** Ethical Hacking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/3iLVTKnrVHAB2QTpxYskA?mode=page)

---

## Types of Scanning
1. **Network Scanning:** Identify live hosts in a network.
2. **Port Scanning:** Identify open TCP/UDP ports (`0–1023` Well-known, `1024–49151` Registered, `49152–65535` Dynamic).
3. **Vulnerability Scanning:** Detect missing patches, weak services, and misconfigurations.

### TCP/IP Flags
`SYN` (Synchronize) · `ACK` (Acknowledge) · `PSH` (Push) · `URG` (Urgent) · `FIN` (Finish) · `RST` (Reset)

---

## 1. Nmap (Network Mapper)

```bash
# Target selection
nmap 192.168.1.2                        # Single IP or domain
nmap 192.168.1.2 192.168.2.2            # Multiple targets
nmap 192.168.1.1-250                    # IP range
nmap 192.168.1.0/24                     # CIDR subnet
nmap -iL targets.txt                    # Targets from file
nmap --exclude 192.168.1.10 192.168.1.0/24

# Scan types & discovery
nmap -sn 192.168.1.0/24                 # Ping scan (host discovery only)
nmap -Pn 192.168.1.1                    # Skip host discovery (bypass ping block)
nmap -sS 192.168.1.2                    # TCP SYN (Stealth) scan
nmap -sT 192.168.1.2                    # TCP Connect scan
nmap -sU 192.168.1.2                    # UDP scan
nmap -sA 192.168.1.2                    # TCP ACK scan (firewall rule mapping)

# Ports, versions & OS
nmap -p 80,443 192.168.1.2              # Specific ports
nmap -p 1-1000 192.168.1.2              # Port range
nmap -sV 192.168.1.2                    # Service version detection
nmap -O 192.168.1.2                     # OS detection
nmap -A 192.168.1.2                     # Aggressive (OS + version + scripts + traceroute)

# Nmap Scripting Engine (NSE)
nmap -sC 192.168.1.2                    # Default scripts
nmap --script http-title 192.168.1.1
nmap --script=vuln 192.168.1.1
nmap --script=ssl-enum-ciphers,vuln 192.168.1.1
ls /usr/share/nmap/scripts/             # Browse NSE scripts

# Save output (-oN Text, -oX XML, -oG Grepable, -oA All)
nmap 192.168.1.1 -oN scan.txt
```

---

## 2. Netcat (`nc`)

```bash
nc -zv 192.168.1.1 80                                  # Check single port
nc -zv 192.168.1.1 20-1000                             # Port range scan
nc -lvnp 1234                                          # Start TCP listener
nc 192.168.1.100 1234                                  # Connect to listener
cat file.txt | nc 192.168.1.2 1234                     # Send file
nc -l 1234 > received_file.txt                         # Receive file
echo -e "HEAD / HTTP/1.1\r\n\r\n" | nc example.com 80  # Banner grabbing
nc -l -p 4444 -e /bin/bash                             # Bind shell
nc -u 192.168.1.1 53                                   # UDP mode
```

---

## 3. Netdiscover (ARP Network Discovery)

```bash
sudo netdiscover                        # Auto mode
sudo netdiscover -r 192.168.1.0/24      # Scan specific subnet
sudo netdiscover -i eth0                # Specific interface
sudo netdiscover -p                     # Passive mode (listen only)
sudo netdiscover -f                     # Fast mode
```

---

## 4. NetBIOS (`nbtscan`)

```bash
nbtscan 192.168.1.0/24
nbtscan -v -e 192.168.1.0/24            # Verbose extended output
nbtscan -f ip_list.txt                  # Scan IPs from file
```

---

## 5. GUI & Vulnerability Scanners
- **Zenmap:** GUI frontend for Nmap (`Quick Scan`, `Intense Scan`, `Ping Scan`, `Slow Comprehensive Scan`).
- **Angry IP Scanner / Advanced IP Scanner:** Fast cross-platform IP & port scanners (`ipscan`).
- **OpenVAS (GVM):** Full vulnerability scanner (`sudo apt install -y gvm`, `sudo gvm-setup`, `sudo gvm-start` → `https://127.0.0.1:9392`).
