from netfilterqueue import NetfilterQueue
from scapy.all import IP, TCP
from modules import exporter

IGNORED_PORTS = {22, 9118}

def process(pkt):
    packet = IP(pkt.get_payload())

    if packet.haslayer(TCP):
        dport = packet[TCP].dport
        ip_src = packet[IP].src

        if dport == 4444:
            dport = 22

        if dport not in IGNORED_PORTS:
            exporter.add_con(ip_src, dport)
            print(f"[SNIFFER] {ip_src} -> {dport}")

    pkt.accept() # Don't DROP

def sniff():
    nfq = NetfilterQueue()
    nfq.bind(1, process)
    print("[SNIFFER] Listening for connections...")
    nfq.run()