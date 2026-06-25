# Port Scanner

A Python tool that scans a host for open ports and identifies running services.

## What it does
- Scans 12 common ports on a target host
- Identifies what service is running on each open port
- Reports open vs closed ports

## How to run

```
python port_scanner.py
```

## Example

```
Port Scanner
------------
WARNING: Only scan systems you own or have permission to scan.

Enter IP address or hostname to scan: 127.0.0.1

Scanning 127.0.0.1...
----------------------------------------
Port 22 (SSH) - closed
Port 80 (HTTP) - OPEN
Port 443 (HTTPS) - OPEN
----------------------------------------
Found 2 open port(s).
```

## Important

Only use this tool on systems you own or have explicit permission to scan. Unauthorized port scanning may be illegal.
