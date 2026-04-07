#!/usr/bin/env python3
"""
Simple HTTP Server for Samuel Girma's Portfolio
Run this script to serve your website locally
"""

import http.server
import socketserver
import webbrowser
import os
import sys

# Set the port
PORT = 8000

# Change to the script's directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()
    
    def log_message(self, format, *args):
        """Custom log message to show only important info"""
        if '404' in format:
            print(f"⚠️  404 Error: {args[0] if args else 'File not found'}")
        else:
            print(f"✅ {format % args}")

def start_server():
    """Start the local server"""
    
    print("=" * 60)
    print("🚀 Samuel Girma's Portfolio - Local Server")
    print("=" * 60)
    print(f"📍 Server running at: http://localhost:{PORT}")
    print(f"📁 Serving directory: {os.getcwd()}")
    print("🌐 Open your browser and navigate to the URL above")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 60)
    print("\n📝 Note: Some files (assets, videos, audio) may show 404 errors")
    print("   This is normal - the website will still work perfectly!")
    print("=" * 60)
    
    # Try to open browser automatically
    try:
        webbrowser.open(f'http://localhost:{PORT}')
        print("🌍 Browser opened automatically!")
    except:
        print("💡 Could not open browser automatically")
        print(f"   Please manually open: http://localhost:{PORT}")
    
    # Create server
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"🔥 Server started on port {PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n⏹️  Server stopped by user")
            httpd.server_close()

if __name__ == "__main__":
    start_server()
