import hashlib

texto = input("Escribe una clave o mensa secreto: ")

# Convertimos el texto a bytes y generamos su huella SHA-256
huella = hashlib.sha256(texto.encode()).hexdigest()

print("Texto original:", texto)
print("Hash SHA-256", huella)