# Footprinting: GUI & Web-Based Tools

> **Category:** Ethical Hacking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/VFCUF4XWoraAwjxOk_MdA?mode=page)

---

## Google Dorking (Advanced Search)

### Core Operators
| Operator | Purpose | Example |
| :--- | :--- | :--- |
| `site:` | Restrict to a specific domain | `site:example.com` |
| `filetype:` | Search specific file extensions | `filetype:pdf` |
| `intitle:` | Match words in page title | `intitle:"financial report"` |
| `inurl:` | Match words in URL | `inurl:dashboard` |
| `" "` | Exact phrase match | `"confidential report"` |

### Example Queries
```text
site:example.com filetype:pdf intitle:graph
site:example.com filetype:jpg "annual report"
filetype:ppt intitle:graph "sales data"
intitle:index.of "graphs" filetype:png
filetype:xls intitle:chart "financial analysis"
```

**GHDB (Google Hacking Database) Categories:** Footholds, Juicy Info, Sensitive Directories, Web Server Detection, Vulnerable Files, Error Messages, Login Portals, Online Devices.

---

## DNS Reconnaissance

### Key DNS Record Types
| Record | Purpose |
| :--- | :--- |
| `A` / `AAAA` | Domain → IPv4 / IPv6 address |
| `CNAME` | Canonical name (domain alias) |
| `MX` | Mail exchange servers |
| `TXT` | Text records (SPF, DKIM, verification) |
| `NS` | Authoritative name servers |
| `SOA` | Start of Authority (admin email, serial, timers) |
| `PTR` | Reverse DNS (IP → Domain) |
| `SRV` | Service location (VoIP, LDAP) |

### Web-Based Recon & DNS Tools
- **MXToolbox** (`mxtoolbox.com`) — DNS lookup & mail diagnostics
- **DNSDumpster** (`dnsdumpster.com`) — DNS map & subdomain discovery
- **ViewDNS.info** (`viewdns.info`) — Reverse DNS, propagation, DNS report
- **IntoDNS** (`intodns.com`) — DNS health checks
- **Whois.com** (`whois.com/whois/`) — Domain registration & WHOIS data
- **YouGetSignal** (`yougetsignal.com`) — Reverse IP lookup, Open Ports, Visual Traceroute
- **Netcraft Site Report** (`sitereport.netcraft.com`) — Hosting & tech stack
- **Wayback Machine** (`webcf.waybackmachine.org`) — Historical snapshots
- **crt.sh** (`crt.sh`) — Certificate Transparency logs (subdomains)
- **VirusTotal** (`virustotal.com`) — Domain/IP/file threat intelligence

### Subdomain Discovery Sites
- `subdomainfinder.c99.nl` · `dnsdumpster.com` · `nmmapper.com/sys/tools/subdomainfinder/` · `osint.sh/subdomain/` · `subdomainfinder.in` · `bgp.he.net`
- **Desktop / Browser Tools:** **SamSpade** (Windows DNS recon), Chrome Extensions (**Wappalyzer**, **Shodan**, **Hunter**, **Email Finder**, **Netcraft**).
