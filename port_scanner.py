
import socket
import ipaddress
from datetime import datetime

# Common port and service names
services = {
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
    3389: "RDP",
    8080: "HTTP Proxy"
}

print("=" * 50)
print("           PYTHON PORT SCANNER")
print("=" * 50)

# Get target IP
target = input("Enter target IP (default: 127.0.0.1): ").strip()
if not target:
    target = "127.0.0.1"

# Validate IP address
try:
    ipaddress.ip_address(target)
except ValueError:
    print("Error: Invalid IP address!")
    raise SystemExit

# Get port range
try:
    start_port = int(input("Enter starting port (default: 1): ") or 1)
    end_port = int(input("Enter ending port (default: 100): ") or 100)

    if not (1 <= start_port <= end_port <= 65535):
        raise ValueError

except ValueError:
    print("Error: Invalid port range!")
    raise SystemExit

print("\nTarget:", target)
print("Scan started:", datetime.now())
print("-" * 50)

open_ports = []

# Scan ports
for port in range(start_port, end_port + 1):

    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    scanner.settimeout(0.3)

    try:
        result = scanner.connect_ex((target, port))

        if result == 0:
            service = services.get(port, "Unknown")
            open_ports.append(port)

            print(f"[+] Port {port}: OPEN | Service: {service}")

    except OSError as error:
        print(f"Error scanning port {port}: {error}")

    finally:
        scanner.close()

# Display results
print("\n" + "=" * 50)
print("             SCAN SUMMARY")
print("=" * 50)

print("Target IP:", target)
print("Ports scanned:", end_port - start_port + 1)
print("Open ports found:", len(open_ports))

if open_ports:
    print("Open ports:", open_ports)
else:
    print("No open ports found.")

print("Scan completed:", datetime.now())
print("=" * 50)

