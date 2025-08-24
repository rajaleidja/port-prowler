# 🕷️ Port Prowler

Port Prowler is a simple and user-friendly CLI tool for port scanning with support for TCP, UDP, and stealth scans, service and OS detection, multithreading, and output to file.

---

## download

```bash
git clone https://gitea.kood.tech/nikitastrekalov/port-prowler.git
cd port_prowler
pip install -r requirements.txt
```

> better to use sudo:
```bash
sudo python3 port_prowler.py ...
```

---

## examples

**TCP-snanning:**

```bash
sudo python3 port_prowler.py 192.168.101.208 -p 21,22,80 -tcp
```

**UDP-scanning:**

```bash
sudo python3 port_prowler.py 192.168.101.208 -p 53,69,161 -udp
```

**Stealth-scanning (SYN):**

```bash
sudo python3 port_prowler.py 192.168.101.208 -p 20-25 -syn
```

**OS:**

```bash
sudo python3 port_prowler.py 192.168.101.208 -p 80 --os
```

---

### You NEED to Download VM

---

## Project structure

```
port_prowler/
├── port_prowler.py
├── requirements.txt
├── README.md
├── .gitignore
├── scanner/
│   ├── __init__.py
│   ├── tcp.py
│   ├── udp.py
│   ├── stealth.py
│   ├── services.py
│   └── os_detect.py
```
