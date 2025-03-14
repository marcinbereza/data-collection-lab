from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse


def fib(n:int, a:int=0, b:int=1, *c):
    for _ in range(n):
        a, b, *c = b, *c, a+b+sum(c)
    return a

def gcd(a:int, b:int):
    while b:
        a, b = b, a%b
    return a


class HTTPS(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        query_params = parse_qs(parsed_path.query)
        content = ""

        if path=="/":
            content = "Hello to my server"

        elif path=="/fib" and "n" in query_params:
            try:
                n = int(query_params["n"][0])
                content = f"Fibonacci number of given value: {fib(n)}"
            except ValueError:
                content = f"Error: n shoud be whole number."


        elif path=="/gcd" and "a" in query_params and "b" in query_params:
            try:
                a, b = int(query_params["a"][0]), int(query_params["b"][0])
                content = f"GCD number of given values: {gcd(a, b)}"
            except ValueError:
                content = f"Error: a and b shoud be whole number."
        
        else:
            self.send_response(404)
            self.send_header("Content-type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write("404 - Not found the page".encode("utf-8"))

        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(content.encode("utf-8"))


def run_server(port=8000):
    server_address = ("", port)
    httpd = HTTPServer(server_address, HTTPS)
    print(f"Runing server on port: {port}")
    
    httpd.serve_forever()


if __name__=="__main__":
    run_server()