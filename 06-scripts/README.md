# 06 - Scripts

Custom Python and Bash automation scripts for authorized reconnaissance, scanning, hashing, and log analysis. All scripts use standard libraries with zero external `pip` dependencies.

## Scripts

| Script | Language | Purpose | Quick Usage |
| :--- | :---: | :--- | :--- |
| [port_scanner.py](port_scanner.py) | Python 3 | Multi-threaded TCP port scanner + banner grabbing | `python3 port_scanner.py 192.168.1.10 -p 1-1024 -b` |
| [recon_automator.sh](recon_automator.sh) | Bash | Automated WHOIS, DNS, HTTP headers, WhatWeb & optional Nmap | `./recon_automator.sh example.com --nmap` |
| [subdomain_checker.py](subdomain_checker.py) | Python 3 | Multi-threaded live HTTP/HTTPS subdomain status checker | `python3 subdomain_checker.py -d example.com -w subs.txt` |
| [hash_cracker.py](hash_cracker.py) | Python 3 | Offline dictionary hash cracker & generator (MD5/SHA1/SHA256/SHA512) | `python3 hash_cracker.py -H <hash> -w rockyou.txt` |
| [log_analyzer.py](log_analyzer.py) | Python 3 | SOC log analyzer for Apache/Nginx & SSH `auth.log` | `python3 log_analyzer.py /var/log/auth.log -n 10` |
