import os
from django.http import HttpResponse

# Origens usadas pelo app nativo gerado com Capacitor:
#  - Android (Capacitor 7, androidScheme padrão "https"): https://localhost
#  - iOS: capacitor://localhost
# Sem elas, com DEBUG=False (Render), o navegador do celular bloqueia o login por CORS.
CAPACITOR_ORIGINS = {
    "https://localhost",
    "http://localhost",
    "capacitor://localhost",
    "ionic://localhost",
}


class SimpleCorsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        raw = os.environ.get("CORS_ALLOWED_ORIGINS", "")
        self.allowed_origins = {item.strip().rstrip("/") for item in raw.split(",") if item.strip()}
        self.allowed_origins |= CAPACITOR_ORIGINS

    def __call__(self, request):
        if request.method == 'OPTIONS':
            response = HttpResponse(status=204)
        else:
            response = self.get_response(request)

        origin = request.headers.get("Origin")
        if origin and (origin in self.allowed_origins or os.environ.get("DEBUG", "True").lower() == "true"):
            response["Access-Control-Allow-Origin"] = origin
            response["Vary"] = "Origin"
            response["Access-Control-Allow-Methods"] = "GET, POST, PATCH, OPTIONS"
            response["Access-Control-Allow-Headers"] = "Content-Type, Authorization, X-Requested-With"
            response["Access-Control-Max-Age"] = "86400"
        return response
