import socket

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "Remote Desktop",
    8080: "HTTP Alternate",
}

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        return False

def scan_host(host):
    print(f"\nScanning {host}...")
    print("-" * 40)
    open_ports = []

    for port, service in COMMON_PORTS.items():
        if scan_port(host, port):
            print(f"Port {port} ({service}) - OPEN")
            open_ports.append(port)
        else:
            print(f"Port {port} ({service}) - closed")

    print("-" * 40)
    if open_ports:
        print(f"Found {len(open_ports)} open port(s).")
    else:
        print("No open ports found.")

print("Port Scanner")
print("------------")
print("WARNING: Only scan systems you own or have permission to scan.")
print()
host = input("Enter IP address or hostname to scan (e.g. 127.0.0.1): ").strip()
scan_host(host)
