#!/usr/bin/env python3
import http.server
import socketserver
import json
import datetime

class AlertHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/alert':
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                data = json.loads(post_data.decode('utf-8'))
                
                msg = f"\n🚨 RANSOMWARE ALERT!\nTime: {datetime.datetime.now()}\nMachine: {data['machine']}\nIP: {data['ip']}\n"
                
                print(msg)
                
                with open("alert_log.txt", "a", encoding='utf-8') as f:
                    f.write(msg)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"status": "received"}).encode())
                
            except Exception as e:
                print(f"Error: {e}")
                self.send_response(500)
                self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    PORT = 5002
    with socketserver.TCPServer(("", PORT), AlertHandler) as httpd:
        print(f"🛡️  Defender Alert Server running on port {PORT}")
        print("Waiting for ransomware alerts...")
        httpd.serve_forever()