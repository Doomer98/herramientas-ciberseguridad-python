import urllib.request

url = input("Escribe la wen a auditar (ej. https://google.com): ")
respuesta = urllib.request.urlopen(url)
cabeceras = respuesta.headers

seguridad = [
    "Strict-Transport-Security",
    "X-Frame-Options",
    "Content-Security-Police"
]

print("\n--- REPORTE DE SEGURIDAD WEB ---")
for defensa in seguridad:
    if defensa in cabeceras:
        print("[OK] Protegida con.", defensa)
    else:
        print("[ALERTA] Falta cabecera:", defensa)