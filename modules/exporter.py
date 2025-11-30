import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

metrics = {}
metrics_lock = threading.Lock()

def add_con(src_ip, dst_port):
    with metrics_lock:
        key = (src_ip, dst_port)
        metrics[key] = metrics.get(key, 0) + 1

class MetricsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global metrics

        if self.path != "/metrics":
            self.send_response(404)
            self.end_headers()
            return
        
        # Prometheus exporter content generation
        lines = []
        lines.append("# HELP tcpCon : Number of connections received")
        lines.append("# TYPE tcpCon counter")

        with metrics_lock:
            for (src_ip, dst_port), count in metrics.items():
                lines.append(
                    f'tcpcon{{srcip="{src_ip}", dstport="{dst_port}"}} {count}'
                )

            # Metrics reset after parsing
            metrics = {}

        output = "\n".join(lines) + "\n"

        # HTTP Response
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(output)))
        self.end_headers()
        self.wfile.write(output.encode())

def serve():
    server = HTTPServer(("0.0.0.0", 9118), MetricsHandler)
    print("[ Exporter ] - Prometheus Exporter listening on port 9118 (/metrics)")
    server.serve_forever()