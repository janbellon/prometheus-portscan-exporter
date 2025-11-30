import threading
from modules import tarpitter, exporter, sniffer

if __name__ == "__main__":
    threading.Thread(target=tarpitter.listen, daemon=True).start()
    threading.Thread(target=sniffer.sniff, daemon=True).start()
    exporter.serve()