import socket
import time
import threading

def _tcp_tarpit(conn):
    try:
        while True:
            conn.recv(1024)
            time.sleep(10)

    except Exception:
        pass

def listen():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    s.bind(("0.0.0.0", 4444))
    s.listen(256)
    print("[ Listener ] - Waiting for connections...")

    while True:
        conn, addr = s.accept()
        threading.Thread(target=_tcp_tarpit, args=(conn,), daemon=True).start()