#!/usr/bin/env python3
"""Fast multi-threaded TCP port scanner with optional banner grabbing."""

import argparse
import concurrent.futures
import socket
from datetime import datetime


def scan_port(target_ip: str, port: int, timeout: float, grab_banner: bool) -> tuple[int, str, str] | None:
    """Attempt TCP connection to a port and optionally read a service banner."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        if sock.connect_ex((target_ip, port)) != 0:
            return None

        try:
            service = socket.getservbyport(port, "tcp")
        except OSError:
            service = "unknown"

        banner = ""
        if grab_banner:
            try:
                sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                banner = sock.recv(1024).decode(errors="ignore").splitlines()[0].strip()
            except Exception:
                banner = ""

        return (port, service, banner)


def parse_ports(port_spec: str) -> list[int]:
    """Parse comma-separated ports or ranges (e.g., '22,80,443' or '1-1024')."""
    ports: set[int] = set()
    for part in port_spec.split(","):
        part = part.strip()
        if "-" in part:
            start_s, end_s = part.split("-", 1)
            start, end = int(start_s), int(end_s)
            if not (1 <= start <= end <= 65535):
                raise ValueError(f"Invalid port range: {part}")
            ports.update(range(start, end + 1))
        else:
            port = int(part)
            if not (1 <= port <= 65535):
                raise ValueError(f"Invalid port: {port}")
            ports.add(port)
    return sorted(ports)


def main() -> None:
    parser = argparse.ArgumentParser(description="Multi-threaded TCP Port Scanner")
    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument("-p", "--ports", default="1-1024", help="Ports or range (default: 1-1024)")
    parser.add_argument("-t", "--threads", type=int, default=100, help="Concurrent threads (default: 100)")
    parser.add_argument("--timeout", type=float, default=0.8, help="Socket timeout in seconds (default: 0.8)")
    parser.add_argument("-b", "--banner", action="store_true", help="Attempt banner grabbing on open ports")
    args = parser.parse_args()

    target_ip = socket.gethostbyname(args.target)
    ports = parse_ports(args.ports)

    print(f"[*] Scanning {args.target} ({target_ip}) | {len(ports)} ports | Started: {datetime.now():%H:%M:%S}")
    open_ports: list[tuple[int, str, str]] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = [
            executor.submit(scan_port, target_ip, port, args.timeout, args.banner)
            for port in ports
        ]
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result:
                open_ports.append(result)

    for port, service, banner in sorted(open_ports):
        banner_info = f" | {banner}" if banner else ""
        print(f"  [OPEN] {port}/tcp ({service}){banner_info}")

    print(f"[*] Done. {len(open_ports)} open port(s) found.")


if __name__ == "__main__":
    main()
