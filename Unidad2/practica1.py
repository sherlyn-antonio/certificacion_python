def promedio_calificaciones(calificaciones):
    return sum(calificaciones) / 4

cal1 = float(input("Ingresa la primera calificación: "))
cal2 = float(input("Ingresa la segunda calificación: "))
cal3 = float(input("Ingresa la tercera calificación: "))
cal4 = float(input("Ingresa la cuarta calificación: "))

print(promedio_calificaciones([cal1, cal2, cal3, cal4]))
