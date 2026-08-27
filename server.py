#!/usr/bin/env python3
"""HTTP server with cache-control headers for development."""
import sys
import http.server
import socketserver
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

class ReuseAddrHTTPServer(http.server.HTTPServer):
    allow_reuse_address = True
    allow_reuse_port = True

class CacheControlHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {args[0]}")

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8899
httpd = ReuseAddrHTTPServer(('127.0.0.1', port), CacheControlHandler)
print(f"Serving on http://localhost:{port} (no cache)")
httpd.serve_forever()
