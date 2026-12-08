# Wireshark & `tcpdump` Cheatsheet

> **Category:** Tools & Cheatsheets  
> **Use Case:** Network packet capture, protocol analysis, and traffic troubleshooting

---

## 1. Wireshark Display Filters

```text
ip.addr == 192.168.1.10                 # Traffic to or from IP
ip.src == 192.168.1.10                  # Source IP only
tcp.port == 80 || tcp.port == 443       # HTTP or HTTPS ports
http                                    # All HTTP traffic
http.request.method == "POST"           # HTTP POST requests (logins, forms)
dns                                     # DNS queries & responses
icmp                                    # Ping / ICMP traffic
arp                                     # ARP requests & replies
tcp.flags.syn == 1 && tcp.flags.ack == 0  # TCP SYN packets (scan detection)
http contains "password"                # Search payload for keyword
```

---

## 2. `tcpdump` (CLI Packet Capture)

```bash
# List interfaces
tcpdump -D

# Capture on specific interface
sudo tcpdump -i eth0

# Capture without DNS resolution (-n) and save to .pcap (-w)
sudo tcpdump -i eth0 -n -w capture.pcap

# Filter by host and port
sudo tcpdump -i eth0 -n host 192.168.1.10 and port 80

# Read saved .pcap file
tcpdump -r capture.pcap -n -A | head -n 50
```
