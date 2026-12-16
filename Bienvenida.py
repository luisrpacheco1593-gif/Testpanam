"""Servidor web sencillo que muestra una página de bienvenida.

Solo usa la biblioteca estándar de Python (no requiere instalar nada).

Uso:
    python bienvenida.py
Luego abre http://localhost:8000 en tu navegador.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "localhost"
PUERTO = 8000

PAGINA = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Bienvenido</title>
  <style>
    body {
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: Arial, Helvetica, sans-serif;
      background: linear-gradient(135deg, #4f46e5, #06b6d4);
      color: #fff;
      text-align: center;
    }
    .tarjeta {
      background: rgba(255, 255, 255, 0.15);
      padding: 3rem 4rem;
      border-radius: 16px;
      box-shadow: 0 8px 30px rgba(0, 0, 0, 0.25);
    }
    h1 { margin: 0 0 1rem; font-size: 2.5rem; }
    p { margin: 0; font-size: 1.2rem; }
  </style>
</head>
<body>
  <div class="tarjeta">
    <h1>¡Bienvenido a mi página!</h1>
    <p>Qué gusto tenerte por aquí. Explora y ponte cómodo.</p>
  </div>
</body>
</html>
"""


class Manejador(BaseHTTPRequestHandler):
    def do_GET(self):
        contenido = PAGINA.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(contenido)))
        self.end_headers()
        self.wfile.write(contenido)


if __name__ == "__main__":
    servidor = HTTPServer((HOST, PUERTO), Manejador)
    print(f"Servidor en http://{HOST}:{PUERTO}  (Ctrl+C para detenerlo)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
        servidor.server_close()
