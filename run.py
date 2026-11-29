#!/usr/bin/env python3
"""Start a tiny local web server for this app and open it in your browser.

Usage:  python run.py          (Windows)
        python3 run.py         (macOS / Linux)

Why a server? Browsers block local image and data files when you double-click
index.html (file://). Serving the folder over http://localhost fixes that.
Only Python 3 is needed; nothing is installed and nothing leaves your computer.
"""
import http.server, socketserver, webbrowser, os, sys, threading

os.chdir(os.path.dirname(os.path.abspath(__file__)))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


socketserver.TCPServer.allow_reuse_address = True
httpd = None
for port in range(PORT, PORT + 20):
    try:
        httpd = socketserver.TCPServer(("127.0.0.1", port), Quiet)
        break
    except OSError:
        continue
if httpd is None:
    sys.exit("Could not find a free port. Try: python run.py 9000")

url = "http://localhost:%d/" % port
print("Running at", url, "(press Ctrl+C to stop)")
threading.Timer(0.8, lambda: webbrowser.open(url)).start()
try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\nStopped.")
