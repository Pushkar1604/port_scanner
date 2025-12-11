#!/usr/bin/env python3
"""
Simple TCP port scanner with optional banner grab.
Usage examples:
  python scanner.py --host 127.0.0.1 --ports 20-1024
  python scanner.py --host example.com --ports 22,80,443 --workers 200 --timeout 0.5
"""
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from time import time

def scan_port(host, port, timeout=1.0):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect((host, port))
        try:
            banner = s.recv(1024).decode(errors='ignore').strip()
        except Exception:
            banner = ''
        s.close()
        return (port, True, banner)
    except Exception:
        return (port, False, '')

def parse_ports(ports_str):
    parts = ports_str.split(',')
    ports = set()
    for p in parts:
        if '-' in p:
            a,b = p.split('-',1)
            ports.update(range(int(a), int(b)+1))
        else:
            ports.add(int(p))
    return sorted(ports)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True, help="IP or hostname to scan")
    parser.add_argument("--ports", default="1-1024", help="E.g. '22,80,8000-8100'")
    parser.add_argument("--workers", type=int, default=100)
    parser.add_argument("--timeout", type=float, default=1.0)
    args = parser.parse_args()

    ports = parse_ports(args.ports)
    print(f"Scanning {args.host} -- {len(ports)} ports with {args.workers} workers (timeout {args.timeout}s)")
    start = time()
    open_ports = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futures = {ex.submit(scan_port, args.host, port, args.timeout): port for port in ports}
        for fut in as_completed(futures):
            port, is_open, banner = fut.result()
            if is_open:
                print(f"[OPEN] {port}/tcp  {banner}")
                open_ports.append((port, banner))
    print(f"Finished in {time()-start:.2f}s. {len(open_ports)} open ports found.")

if __name__ == "__main__":
    main()
