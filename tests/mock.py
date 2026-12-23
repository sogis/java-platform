"""Loopback-only HTTP fixture. Never log request headers or bodies."""
import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def respond(self):
        mirror = self.path.startswith('/maven-all/')
        upload = self.path.startswith(('/snapshots/ch/so/agi/', '/releases/ch/so/agi/'))
        if not (mirror or upload) or (mirror and self.command == 'PUT'):
            self.send_error(403)
            return
        account = 'reader' if mirror else 'writer'
        token = base64.b64encode(f'{account}:dummy'.encode()).decode()
        if self.headers.get('Authorization') != 'Basic '+token:
            self.send_response(401)
            self.send_header('WWW-Authenticate','Basic realm="test"')
            self.end_headers()
            return
        print(self.command, self.path, account, flush=True)
        if self.command == 'PUT':
            self.rfile.read(int(self.headers.get('Content-Length',0)))
            self.send_response(201)
            self.end_headers()
        elif mirror and self.path.endswith('.pom'):
            data = b'<project><modelVersion>4.0.0</modelVersion><groupId>org.springframework.boot</groupId><artifactId>spring-boot-dependencies</artifactId><version>4.2.1</version><packaging>pom</packaging></project>'
            self.send_response(200)
            self.send_header('Content-Length',str(len(data)))
            self.end_headers()
            if self.command == 'GET':
                self.wfile.write(data)
        else:
            self.send_error(404)

    do_GET = do_HEAD = do_PUT = respond


HTTPServer(('127.0.0.1',8081),Handler).serve_forever()
