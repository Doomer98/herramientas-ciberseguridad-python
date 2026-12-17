logs = [
    "192.168.1.10 - LOGIN OK",
    "185.220.101.4 - LOGIN FAILED",
    "185.220.101.4 - LOGIN FAILED"
    "192.168.1.15 - LOGIN OK",
    "185.220.101.4 - LOGIN FAILED",
    "10.0.0.5 - LOGIN FAILED"
]

intentos = {}
for linea in logs:
    if "LOGIN FAILED" in linea:
        ip = linea.split(" - ")[0]
        intentos [ip] = intentos.get(ip, 0) + 1

with open("bloqueadas.txt", "w") as archivo:
    for ip, total in intentos.items():
        if total >= 3:
            mensaje = f"ALERTA -> IP bloqueada: {ip} | Intentos: {total}"
            print(mensaje)
            archivo.write(mensaje + "\n") 