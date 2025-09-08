#!/usr/bin/env python3
import http.server
import socketserver
import os
import mimetypes
from urllib.parse import urlparse

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.getcwd(), **kwargs)
    
    def end_headers(self):
        # Disable caching for development
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()
    
    def do_GET(self):
        # Parse the URL
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Handle root path
        if path == '/':
            path = '/index.html'
        
        # Remove leading slash and check if file exists
        file_path = path.lstrip('/')
        
        if os.path.isfile(file_path):
            # Serve the file
            self.path = path
            super().do_GET()
        else:
            # File not found, serve 404
            self.send_response(404)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>404 - Page non trouvee</title>
    <style>
        body { font-family: 'Poppins', sans-serif; text-align: center; padding: 50px; }
        h1 { color: #0BA360; }
        a { color: #0BA360; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <h1>404 - Page non trouvee</h1>
    <p>La page demandee n'existe pas.</p>
    <p><a href="/">Retour a l'accueil</a></p>
</body>
</html>"""
            self.wfile.write(html_content.encode('utf-8'))

def run_server():
    PORT = 5000
    
    with socketserver.TCPServer(("0.0.0.0", PORT), CustomHTTPRequestHandler) as httpd:
        print(f"ESTRUCTURA FINANCIERA - Serveur démarré sur http://0.0.0.0:{PORT}")
        print("Serveur prêt pour les connexions...")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nArrêt du serveur...")
            httpd.shutdown()

if __name__ == "__main__":
    run_server()