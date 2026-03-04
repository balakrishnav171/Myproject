#!/usr/bin/env python
"""
Simple HTTP server for testing the front-end locally.
Visit http://localhost:8000 after running this.
"""

import http.server
import socketserver
import os
from pathlib import Path

PORT = 8000
WEB_DIR = os.path.join(os.path.dirname(__file__), 'web')

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)
    
    def end_headers(self):
        # Add CORS headers for local testing
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

if __name__ == '__main__':
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print("=" * 60)
        print("🌐 Tech Innovation News - Front-End Server")
        print("=" * 60)
        print(f"\n✅ Server started at: http://localhost:{PORT}")
        print(f"📁 Serving files from: {WEB_DIR}")
        print("\n💡 To test locally with the back-end:")
        print("   1. Update API_ENDPOINT in web/app.js to:")
        print("      http://localhost:7071/api/tech_news_function")
        print("   2. Start the Azure Function in another terminal:")
        print("      func start")
        print("\n⌨️  Press Ctrl+C to stop the server")
        print("=" * 60 + "\n")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n✅ Server stopped")
