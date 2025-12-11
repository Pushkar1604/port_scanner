Simple Port Scanner
-------------------
- Scans TCP ports concurrently and optionally grabs a small banner.

Usage:
  python scanner.py --host 127.0.0.1 --ports 20-1024

Installation: 
cd port_scanner
python3 -m venv venv
source venv/bin/activate
# no pip install needed unless you want extra libs

Ethics:
  Only scan hosts/networks you own or have written permission for.
