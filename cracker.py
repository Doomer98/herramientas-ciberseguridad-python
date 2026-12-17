import hashlib

# Simulamos un hash robado de una base de datos (corresponde a "loki.123456")
hash_robado = hashlib.sha256("loki.123456".encode()).hexdigest()

# Diccionario de contraseñas comunes de prueba el atacante
diccionario = ["123456","admin", "password", "peru2026", "loki.123456", "qwerty"]

print("Iniciando ataque dde diccionario contra el hash...")

for intento in diccionario:
    hash_prueba = hashlib.sha256(intento.encode()).hexdigest()
    print("Probando:", intento)

    if hash_prueba == hash_robado:
        print("¡CONTRASEÑA DESCUBIERTA! ->, intento")
        break