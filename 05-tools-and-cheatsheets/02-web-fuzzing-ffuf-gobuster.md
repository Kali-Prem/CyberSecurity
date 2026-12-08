# Web Fuzzing (`ffuf` & `gobuster`)

> **Category:** Tools & Cheatsheets  
> **Use Case:** Directory brute-forcing, file discovery, subdomain/vhost enumeration, parameter fuzzing

---

## 1. `ffuf` (Fuzz Faster U Fool)

```bash
# Directory fuzzing
ffuf -u http://target.com/FUZZ -w /usr/share/wordlists/dirb/common.txt

# Filter by status code or response size
ffuf -u http://target.com/FUZZ -w wordlist.txt -mc 200,301,302,403 -fs 0

# File extension fuzzing
ffuf -u http://target.com/FUZZ -w wordlist.txt -e .php,.html,.txt,.bak

# Virtual Host (VHost) / Subdomain fuzzing
ffuf -u http://target.com -H "Host: FUZZ.target.com" -w subdomains.txt -fs 1234

# GET parameter fuzzing
ffuf -u "http://target.com/page.php?FUZZ=test" -w params.txt -fs 512
```

---

## 2. `gobuster`

```bash
# Directory & file brute-force
gobuster dir -u http://target.com -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -x php,txt,html -t 40

# DNS subdomain brute-force
gobuster dns -d target.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt

# Virtual host brute-force
gobuster vhost -u http://target.com -w subdomains.txt --append-domain
```
