from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
from http.cookies import SimpleCookie

cache = [0,1]
def fib(n):
    while len(cache)<=n:
        cache.append(cache[-1] + cache[-2])
    return cache[n]

def fib_branch(n):
    if n<=1:
        return f"Fib({n}) = {fib(n)}"
    return f"Fib({n}) = <a href='/fib?n={n+1}'>{fib(n-1)}</a> + <a href='/fib?n={n-2}'>{fib(n-2)}</a>"


class FibHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        query_params = parse_qs(parsed_path.query)

        if path=="/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Set-Cookie", "access=True")
            self.end_headers()

            with open("03_fib_start.html", "rb") as f:
                self.wfile.write(f.read())

        elif path=="/fib" and "n" in query_params:
            cookies = SimpleCookie(self.headers.get("Cookie"))

            if "access" not in cookies:
                self.send_header(403)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()


            n = int(query_params["n"][0])
            a = fib_branch(n)
            
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()

            with open("03_fib_branch.html", "r", encoding="utf-8") as f:
                html_template = f.read()

            replace_val = {n, a}
            for val in replace_val:
                html_template = html_template.replace(f"{{val}}", val)
            self.wfile.write(html_template.encode("utf-8"))

        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write("404 - Not found the page.".encode("utf-8"))

if __name__=="__main__":
    HTTPServer(("", 8000), FibHandler).serve_forever()