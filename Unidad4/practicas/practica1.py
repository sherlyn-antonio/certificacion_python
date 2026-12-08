def convertir(minutos):
    horas = minutos // 60
    minutos_restantes = minutos % 60
    return horas, minutos_restantes

texto = input("Ingresa los minutos: ")

try:
    cantidad = int(texto)
except ValueError:
    print("Escribe un número entero")
else:
    resultado = convertir(cantidad)
    print(f"Las horas son: {resultado[0]} y {resultado[1]} minutos")
finally:
    print("Fin del programa")