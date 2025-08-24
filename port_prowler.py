import argparse
from scanner.tcp import tcp_scan
from scanner.tcp import tcp_scan_multiple
from scanner.udp import udp_scan
from scanner.stealth import stealth_scan
from scanner.services import get_service_name
from scanner.os_detect import detect_os
from scanner.save import get_unique_filename
import json



def parse_ports(port_str):
    ports = set()
    for part in port_str.split(','):
        if '-' in part:
            start, end = map(int, part.split('-'))
            ports.update(range(start, end + 1))
        else:
            ports.add(int(part))
    return sorted(ports)

def main():
    parser = argparse.ArgumentParser(description="Port Prowler 🕷️ - Simple Port Scanner")
    parser.add_argument("ip", help="Target IP address")
    parser.add_argument("-p", "--ports", required=True, help="Ports to scan (e.g. 80,443 or 20-25)")
    parser.add_argument("-tcp", action="store_true", help="Perform TCP scan")
    parser.add_argument("-udp", action="store_true", help="Perform UDP scan")
    parser.add_argument("-syn", "--stealth", action="store_true", help="Perform Stealth (SYN) scan")
    parser.add_argument("--os", action="store_true", help="Attempt OS detection")
    parser.add_argument("-f", help="Save scan results to a file (JSON format)")

    args = parser.parse_args()
    if not (args.tcp or args.udp or args.stealth or args.os):
        print("\nNo scan type specified. Please choose at least one scan type: -tcp, -udp, -syn, or --os.\n")
        parser.print_help()
        exit(1)

    ip = args.ip
    ports = parse_ports(args.ports)
    all_results = {
    "ip": ip,
    "tcp": [],
    "udp": [],
    "stealth": [],
    "os": None
}

    if args.tcp:
        print(f"Scanning {ip} with TCP...")
        results = tcp_scan_multiple(ip, ports)
        for port, state in results.items():
            service = get_service_name(port)
            print(f"Port {port} ({service}): {state}")
            all_results["tcp"].append({"port": port, "service": service, "state": state})
    
    if args.udp:
        print(f"Scanning {ip} with UDP...")
        results = udp_scan(ip, ports)
        for port, state in results.items():
            service = get_service_name(port)
            print(f"Port {port} ({service}): {state}")
            all_results["udp"].append({"port": port, "service": service, "state": state})

    if args.stealth:
        print(f"Stealth scanning {ip}...")
        results = stealth_scan(ip, ports)
        for port, state in results.items():
            service = get_service_name(port)
            print(f"Port {port} ({service}): {state}")
            all_results["stealth"].append({"port": port, "service": service, "state": state})

    if args.os:
        print(f"Trying to detect OS of {ip}...")
        os_result = detect_os(ip)
        print(f"OS: {os_result}")
        all_results["os"] = os_result

    if args.f:
        filename = get_unique_filename(args.f)
        with open(filename, "w") as f:
            json.dump(all_results, f, indent=2)
        print(f"\nResults saved to {filename}")

if __name__ == "__main__":
    main()
