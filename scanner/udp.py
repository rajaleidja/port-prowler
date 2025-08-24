from scapy.all import IP, UDP, ICMP, sr1, Raw
import time

def udp_scan_port(ip, port, timeout=2):
    pkt = IP(dst=ip)/UDP(dport=port)/Raw(load="PortProwlerTest")
    try:
        resp = sr1(pkt, timeout=timeout, verbose=0)
    except Exception as e:
        print(f"[ERROR] UDP scan error on port {port}: {e}")
        return 'error'

    if resp is None:
        print(f"[DEBUG] Port {port}: No response (open|filtered)")
        return "open|filtered"
    elif resp.haslayer(UDP):
        return "open"
    elif resp.haslayer(ICMP):
        icmp = resp.getlayer(ICMP)
        print(f"[DEBUG] Port {port}: ICMP type={icmp.type}, code={icmp.code}")
        if icmp.type == 3 and icmp.code == 3:
            return "closed"
    else:
        return "filtered"

def udp_scan(ip, ports):
    results = {}
    for port in ports:
        state = udp_scan_port(ip, port, timeout=2)
        results[port] = state
        time.sleep(0.1)
    return results