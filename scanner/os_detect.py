from scapy.all import IP, ICMP, sr1, TCP, conf

conf.verb = 0

def detect_os(ip, port=80, timeout=1):
    pkt = IP(dst=ip)/TCP(dport=port, flags="S")
    resp = sr1(pkt, timeout=timeout)

    if resp is None or not resp.haslayer(IP):
        return "Unknown"

    ttl = resp.ttl
    window = resp.getlayer(TCP).window if resp.haslayer(TCP) else 0

    if ttl >= 128:
        if window in [8192, 16384]:
            return "Windows"
    elif ttl >= 64:
        if window in [5840, 14600]:
            return "Linux"
        elif window == 65535:
            return "FreeBSD"
    elif ttl >= 254:
        return "Cisco/IOS"

    return f"Unknown (TTL={ttl}, Window={window})"
