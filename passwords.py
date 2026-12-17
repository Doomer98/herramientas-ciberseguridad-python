clave = input("Escribe una contraseña para auditar: ")

puntos = 0
tiene_numero = False
tiene_mayuscula = False
tiene_simbolo = False
if len(clave) >- 8:
    puntos += 1
for letra in clave:
    if letra.isdigit():
        tiene_numero = True
    elif letra.isupper():
        tiene_mayuscula = True   
    elif not letra.isalnum():
        tiene_simbolo = True

if tiene_numero:
    puntos += 1
if tiene_mayuscula:
    puntos += 1
if tiene_simbolo:
    puntos += 1

print("Puntuacion de seguridad.", puntos, "/ 4")



if puntos <=2:
    print("Estado: DEBIL (Facil de hackear)")
elif puntos == 3:
    print("Estado: MEDIA (Mejorable)")
else:
    print("Estado: FUERTE (Segura)")
    