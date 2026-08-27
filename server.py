import urllib.request
import urllib.error
from http.server import HTTPServer, SimpleHTTPRequestHandler

class TechnocoreProxy(SimpleHTTPRequestHandler):
    def do_GET(self):
        # Tarayıcıdan API isteği gelirse:
        if self.path == '/api/feed':
            try:
                req = urllib.request.Request("https://technocore.chat/technocore?limit=20")
                
                # Güvenlik duvarını aşmak için standart bir Chrome tarayıcı taklidi yapıyoruz
                req.add_header('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
                req.add_header('Accept', 'application/json, text/plain, */*')
                
                with urllib.request.urlopen(req) as response:
                    data = response.read()
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(data)
                
            # Eğer hata olursa terminale detaylı sebebini yazdır
            except urllib.error.HTTPError as e:
                print(f"\n[!] Technocore sunucusu reddetti: HTTP {e.code} - {e.reason}")
                self.send_response(500)
                self.end_headers()
            except Exception as e:
                print(f"\n[!] Beklenmeyen Hata: {str(e)}")
                self.send_response(500)
                self.end_headers()
        else:
            # Diğer durumlarda index.html'i servis et
            super().do_GET()

if __name__ == '__main__':
    port = 8080
    print(f"Web Explorer 0.0.0.0:{port} portunda çalışıyor...")
    HTTPServer(('0.0.0.0', port), TechnocoreProxy).serve_forever()
