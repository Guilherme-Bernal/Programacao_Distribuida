from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(b'Hello, world!')

if __name__ == '__main__':
    httpd = HTTPServer(('localhost', 50007), SimpleHTTPRequestHandler)
    print('Serving on http://localhost:50007')
    httpd.serve_forever()
