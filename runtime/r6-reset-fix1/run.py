from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import threading,webbrowser
html=Path(__file__).with_name('PENTAGON_ALIGN01_R6_V2.html')
class Local(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  data=html.read_bytes()
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
def start():
 for port in [8080,8081]:
  try:server=ThreadingHTTPServer(('127.0.0.1',port),Local)
  except OSError:continue
  threading.Thread(target=server.serve_forever,daemon=True).start()
  return server,'http://127.0.0.1:%s/'%port
 raise RuntimeError('8080 and 8081 unavailable')
if __name__=='__main__':
 server,url=start();print(url);webbrowser.open(url)
 try:input('Press Enter to stop.')
 finally:server.shutdown()
