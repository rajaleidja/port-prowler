from scapy.all import IP, TCP, sr1, conf

def stealth_scan(ip, ports, timeout=1):
    conf.verb = 0 
    results = {}

    for port in ports:
        pkt = IP(dst=ip)/TCP(dport=port, flags="S")
        resp = sr1(pkt, timeout=timeout)

        if resp is None:
            results[port] = "Filtered (no response)"
        elif resp.haslayer(TCP):
            if resp[TCP].flags == 0x12:
                results[port] = "Open"
                rst_pkt = IP(dst=ip)/TCP(dport=port, flags="R")
                sr1(rst_pkt, timeout=timeout)
            elif resp[TCP].flags == 0x14:
                results[port] = "Closed"
            else:
                results[port] = f"Unknown TCP response: {resp[TCP].flags}"
        else:
            results[port] = "Unknown (non-TCP response)"

    return results
