#!/usr/bin/env python3
"""Multi-threaded live subdomain HTTP/HTTPS status checker."""

import argparse
import concurrent.futures
import ssl
import urllib.error
import urllib.request


def check_subdomain(host: str, timeout: float) -> tuple[str, int | str] | None:
    """Probe HTTPS then HTTP for a host and return (url, status_code) if reachable."""
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    for scheme in ("https", "http"):
        url = f"{scheme}://{host}"
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx if scheme == "https" else None) as resp:
                return (url, resp.status)
        except urllib.error.HTTPError as err:
            return (url, err.code)
        except Exception:
            continue
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Live Subdomain HTTP/HTTPS Checker")
    parser.add_argument("-d", "--domain", help="Base domain (combines with wordlist prefixes)")
    parser.add_argument("-w", "--wordlist", required=True, help="File with subdomains or full hostnames (one per line)")
    parser.add_argument("-t", "--threads", type=int, default=30, help="Concurrent threads (default: 30)")
    parser.add_argument("--timeout", type=float, default=3.0, help="Request timeout in seconds (default: 3.0)")
    args = parser.parse_args()

    with open(args.wordlist, "r", encoding="utf-8", errors="ignore") as fh:
        entries = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

    hosts = [f"{e}.{args.domain}" if args.domain and "." not in e else e for e in entries]
    print(f"[*] Checking {len(hosts)} host(s)...")

    live: list[tuple[str, int | str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = [executor.submit(check_subdomain, host, args.timeout) for host in hosts]
        for future in concurrent.futures.as_completed(futures):
            res = future.result()
            if res:
                live.append(res)
                print(f"  [{res[1]}] {res[0]}")

    print(f"[*] Done. {len(live)}/{len(hosts)} host(s) responded.")


if __name__ == "__main__":
    main()
