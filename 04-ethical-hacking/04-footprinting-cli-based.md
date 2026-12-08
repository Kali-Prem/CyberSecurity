# Footprinting: Command-Line (CLI) Tools

> **Category:** Ethical Hacking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/Rc-J-S_DdMEEjmgDrCxuC?mode=page)

---

## 1. WHOIS & DNS Enumeration

```bash
whois example.com                       # Domain registration & owner info
nslookup example.com                    # Basic DNS query

dig example.com                         # Detailed DNS lookup
dig example.com MX                      # Mail servers
dig example.com NS                      # Authoritative name servers

dnsenum example.com
dnsenum --enum example.com              # Full enum (records, reverse, zone transfer)
dnsenum example.com -o output.txt       # Save output
dnsenum -f subdomains.txt example.com   # Brute-force subdomains

dmitry -p example.com                   # Scan open ports
dmitry -s example.com                   # Find subdomains
dmitry -i example.com                   # WHOIS lookup
dmitry -winsep example.com              # Full scan
```

---

## 2. Ping & Traceroute

```bash
ping example.com
ping -4 example.com                     # Force IPv4
ping -c 10 example.com                  # Send 10 packets

traceroute example.com                  # Linux/macOS
traceroute -n example.com               # Show IPs only (no DNS)
traceroute -w 10 example.com            # Wait 10s for slow networks
traceroute -T example.com               # Use TCP (firewall bypass)
tracert example.com                     # Windows
```

---

## 3. Subdomain & OSINT Enumeration

### `sublist3r`
```bash
sublist3r -d example.com
sublist3r -d example.com -o subdomains.txt
```

### `theHarvester`
Gathers emails, subdomains, IPs, hostnames, banners, and public employee info:
```bash
theHarvester -d example.com -b google
theHarvester -d example.com -b bing
theHarvester -d example.com -b hunter -apikey YOUR_API_KEY
theHarvester -d example.com -b shodan -apikey YOUR_API_KEY
theHarvester -d example.com -b google -f output.txt
```

---

## 4. WAF & Web Technology Detection

```bash
whatweb example.com                     # Identify web technologies & CMS
wafw00f example.com                     # Detect Web Application Firewall (WAF)
```

---

## 5. GitHub Recon Tools
- **BillCipher:** [github.com/bahatiphill/BillCipher](https://github.com/bahatiphill/BillCipher)
- **Subfinder:** [github.com/projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder)
- **Infoga:** [github.com/The404Hacking/Infoga](https://github.com/The404Hacking/Infoga)
