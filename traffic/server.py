"""Hola Ruta traffic adapter. Run behind an HTTPS reverse proxy."""
import hmac
import json
import math
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import urlopen


def coordinates(query, name):
    lat, lon = (float(value) for value in query[name][0].split(","))
    if not all(map(math.isfinite, (lat, lon))) or not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise ValueError("Coordenadas inválidas")
    return f"{lat:.6f},{lon:.6f}"


def map_routes(payload):
    result = []
    for route in payload["routes"][:3]:
        summary = route["summary"]
        points = [[point["longitude"], point["latitude"]]
                  for leg in route["legs"] for point in leg["points"]]
        if len(points) < 2:
            continue
        result.append({
            "distance": summary["lengthInMeters"],
            "duration": summary["travelTimeInSeconds"],
            "delay": summary.get("trafficDelayInSeconds", 0),
            "geometry": {"type": "LineString", "coordinates": points},
        })
    if not result:
        raise ValueError("Sin rutas")
    return {"source": "tomtom", "routes": result}


def calculate(origin, destination, api_key):
    params = urlencode({
        "key": api_key, "traffic": "true", "routeType": "fastest",
        "travelMode": "car", "maxAlternatives": 2, "routeRepresentation": "polyline",
    })
    url = f"https://api.tomtom.com/routing/1/calculateRoute/{origin}:{destination}/json?{params}"
    with urlopen(url, timeout=7) as response:
        return map_routes(json.load(response))


def handler(api_key, token):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            # The request URL contains a driver's GPS location.
            pass

        def reply(self, status, result):
            data = json.dumps(result, allow_nan=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            path = urlsplit(self.path)
            if path.path != "/routes":
                return self.reply(404, {"error": "Ruta de API desconocida"})
            if not hmac.compare_digest(
                    self.headers.get("Authorization", "").encode("utf-8"),
                    ("Bearer " + token).encode("utf-8")):
                return self.reply(401, {"error": "Acceso requerido"})
            try:
                query = parse_qs(path.query)
                origin = coordinates(query, "origin")
                destination = coordinates(query, "destination")
            except (KeyError, ValueError):
                return self.reply(400, {"error": "Coordenadas inválidas"})
            try:
                result = calculate(origin, destination, api_key)
            except (OSError, KeyError, ValueError, TypeError):
                return self.reply(502, {"error": "Proveedor de tráfico no disponible"})
            return self.reply(200, result)

    return Handler


if __name__ == "__main__":
    api_key = os.environ.get("TOMTOM_API_KEY")
    token = os.environ.get("HOLA_RUTA_TOKEN")
    if not api_key or not token:
        raise SystemExit("Configura TOMTOM_API_KEY y HOLA_RUTA_TOKEN.")
    address = (os.environ.get("HOLA_RUTA_BIND", "127.0.0.1"), int(os.environ.get("PORT", "8080")))
    ThreadingHTTPServer(address, handler(api_key, token)).serve_forever()
