# Port scan exporter
This program listens on tcp ports, tarpits them and saves the data so that it can be parsed by prometheus for monitoring.

## Installation
### Configuring the network

Install libnetfilter
```bash
apt install -y libnfnetlink-dev libnetfilter-queue-dev libmnl-dev build-essential python3-dev
```

Activate ipv4 routing
```bash
sysctl -w net.ipv4.ip_forward=1
echo "net.ipv4.ip_forward=1" >> /etc/sysctl.conf
```

Configure iptables
```bash
iptables -A INPUT -p tcp --dport 22 -j ACCEPT
iptables -A INPUT -p tcp --dport 9118 -j ACCEPT
iptables -t mangle -A PREROUTING -p tcp --syn -m multiport ! --dports 22,9118 -j NFQUEUE --queue-num 1
iptables -t nat -A PREROUTING -p tcp -m multiport ! --dports 22,9118 -j REDIRECT --to-ports 4444
```

### Installing the exporter

Clone the repository
```bash
git clone https://gitlab.enpos.fr/enpos/admin/monitoring/grafana/prometheus/scan-exporter
cd scan-exporter
```

Create a python venv and install pip packages
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a systemd service
```bash
[Unit]
Description=Scan Detector TPROXY Listener
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=/path/to/scan-exporter
ExecStart=/usr/bin/python3 /path/to/scan-exporter/main.py
Restart=always
RestartSec=3

# Utilisé pour les sockets IP_TRANSPARENT
AmbientCapabilities=CAP_NET_ADMIN CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_ADMIN CAP_NET_BIND_SERVICE

[Install]
WantedBy=multi-user.target
```