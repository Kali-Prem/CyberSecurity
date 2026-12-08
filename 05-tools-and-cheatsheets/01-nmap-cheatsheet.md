# Nmap Cheatsheet

> **Category:** Tools & Cheatsheets  
> **Use Case:** Network discovery, port scanning, service/OS detection, vulnerability scripts

---

## Host Discovery
```bash
nmap -sn 192.168.1.0/24                 # Ping sweep (no port scan)
nmap -Pn 192.168.1.10                   # Skip ping (treat host as online)
```

## Port Scanning
```bash
nmap -sS 192.168.1.10                   # TCP SYN (Stealth) scan (requires root)
nmap -sT 192.168.1.10                   # TCP Connect scan
nmap -sU --top-ports 50 192.168.1.10    # Top 50 UDP ports
nmap -p 22,80,443 192.168.1.10          # Specific ports
nmap -p- 192.168.1.10                   # All 65,535 TCP ports
nmap --top-ports 1000 192.168.1.10      # Top 1000 ports
```

## Service, OS & Script Enumeration
```bash
nmap -sV -sC 192.168.1.10               # Version detection + default NSE scripts
nmap -A 192.168.1.10                    # Aggressive (OS + Version + Scripts + Traceroute)
nmap -O 192.168.1.10                    # OS fingerprinting
nmap --script=vuln 192.168.1.10         # Run vulnerability detection scripts
nmap --script=smb-enum-shares -p 445 192.168.1.10
```

## Speed & Output
```bash
nmap -T4 -p- -sV -oA full_scan 192.168.1.10   # Fast timing, save .nmap, .xml, .gnmap
nmap -iL targets.txt -oN results.txt          # Scan from file, save normal output
```
