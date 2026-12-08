#!/usr/bin/env bash
# Automated Domain Reconnaissance Script (Authorized Testing Only)
# Usage: ./recon_automator.sh <domain> [--nmap]

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <domain> [--nmap]"
  exit 1
fi

DOMAIN="$1"
RUN_NMAP="${2:-}"
OUT_DIR="recon_${DOMAIN}_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$OUT_DIR"

echo "[*] Output directory: $OUT_DIR"

if command -v whois >/dev/null 2>&1; then
  echo "[+] Running WHOIS..."
  whois "$DOMAIN" > "$OUT_DIR/whois.txt" 2>&1 || true
fi

if command -v dig >/dev/null 2>&1; then
  echo "[+] Gathering DNS records..."
  {
    for rtype in A AAAA MX NS TXT SOA; do
      echo "=== $rtype ==="
      dig +short "$DOMAIN" "$rtype"
    done
  } > "$OUT_DIR/dns_records.txt"
fi

if command -v curl >/dev/null 2>&1; then
  echo "[+] Fetching HTTP headers..."
  curl -sIL --max-time 10 "https://$DOMAIN" > "$OUT_DIR/http_headers.txt" 2>&1 || \
    curl -sIL --max-time 10 "http://$DOMAIN" > "$OUT_DIR/http_headers.txt" 2>&1 || true
fi

if command -v whatweb >/dev/null 2>&1; then
  echo "[+] Running WhatWeb..."
  whatweb "$DOMAIN" > "$OUT_DIR/whatweb.txt" 2>&1 || true
fi

if [[ "$RUN_NMAP" == "--nmap" ]] && command -v nmap >/dev/null 2>&1; then
  echo "[+] Running top-1000 Nmap service scan..."
  nmap -sV -T4 --top-ports 1000 -oN "$OUT_DIR/nmap.txt" "$DOMAIN" >/dev/null 2>&1 || true
fi

echo "[*] Recon complete! Files saved in $OUT_DIR/"
