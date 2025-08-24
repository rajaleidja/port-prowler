import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

def tcp_scan(ip, port, timeout=1):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((ip, port))
            if result == 0:
                return "Open"
            elif result == errno.ECONNREFUSED:
                return "Closed"
            else:
                return "Filtered"
    except socket.timeout:
        return "Filtered"
    except Exception:
        return "Filtered"

def tcp_scan_multiple(ip, ports, threads=50):
    results = {}

    with ThreadPoolExecutor(max_workers=threads) as executor:
        future_to_port = {executor.submit(tcp_scan, ip, port): port for port in ports}

        for future in as_completed(future_to_port):
            port = future_to_port[future]
            try:
                state = future.result()
                results[port] = state
            except Exception:
                results[port] = "Error"

    print(f"Scanned {len(results)} ports in parallel.")
    return results
