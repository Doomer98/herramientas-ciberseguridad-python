import socket

ip = input("Escribe la IP a escaneaar (ej. 127.0.0.1): ")
print("Escaneando puertos del 1 al 1024 en", ip, "...")

for puerto in range(1, 1025):
	conexion = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	conexion.settimeout(0.05)
	resultado = conexion.connect_ex((ip, puerto))

	if resultado == 0:
	    print("Puerto", puerto, "->ABIERTO")

conexion.close()
print("Escaneo terminado.")