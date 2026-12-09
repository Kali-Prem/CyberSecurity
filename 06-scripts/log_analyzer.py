#!/usr/bin/env python3
"""Security Log Analyzer for Web (Apache/Nginx) and SSH auth.log files."""

import argparse
import re
from collections import Counter

IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
WEB_STATUS_RE = re.compile(r'"\s+(\d{3})\s+')
SUSPICIOUS_PATHS = ("/admin", "/wp-login", "/.env", "/etc/passwd", "../", "union select", "<script")


def analyze_log(path: str, top_n: int) -> None:
    """Summarize top IPs, HTTP status codes, suspicious requests, and failed SSH logins."""
    ip_counts: Counter[str] = Counter()
    status_counts: Counter[str] = Counter()
    ssh_failed_ips: Counter[str] = Counter()
    suspicious_hits: list[str] = []

    with open(path, "r", encoding="utf-8", errors="ignore") as fh:
        for line_no, line in enumerate(fh, 1):
            ips = IP_RE.findall(line)
            if ips:
                ip_counts[ips[0]] += 1

            status_match = WEB_STATUS_RE.search(line)
            if status_match:
                status_counts[status_match.group(1)] += 1

            lower = line.lower()
            if "failed password" in lower or "authentication failure" in lower:
                if ips:
                    ssh_failed_ips[ips[-1]] += 1

            if any(pat in lower for pat in SUSPICIOUS_PATHS):
                suspicious_hits.append(f"Line {line_no}: {line.strip()[:120]}")

    print(f"=== Log Analysis: {path} ===")
    print(f"\n[Top {top_n} Source IPs]")
    for ip, count in ip_counts.most_common(top_n):
        print(f"  {ip:<18} {count}")

    if status_counts:
        print("\n[HTTP Status Codes]")
        for code, count in sorted(status_counts.items()):
            print(f"  {code}: {count}")

    if ssh_failed_ips:
        print(f"\n[Top {top_n} Failed SSH Login IPs]")
        for ip, count in ssh_failed_ips.most_common(top_n):
            print(f"  {ip:<18} {count}")

    if suspicious_hits:
        print(f"\n[Suspicious Lines ({len(suspicious_hits)} total, showing up to {top_n})]")
        for hit in suspicious_hits[:top_n]:
            print(f"  {hit}")


def main() -> None:
    parser = argparse.ArgumentParser(description="SOC / Blue-Team Security Log Analyzer")
    parser.add_argument("logfile", help="Path to access.log or auth.log")
    parser.add_argument("-n", "--top", type=int, default=10, help="Number of top entries to display (default: 10)")
    args = parser.parse_args()
    analyze_log(args.logfile, args.top)


if __name__ == "__main__":
    main()
