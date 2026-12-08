
def calcular(precio1, precio2, precio3):
    total = precio1 + precio2 + precio3
    print(f"El total a pagar es: ${total}")
    return total


def calcular_IVA(total):
    total_con_iva = total * 0.16
    print(f"Total con IVA: ${total_con_iva}")
    return total_con_iva


def ventaTotal(total, iva):
    venta_total = total + iva
    print(f"Venta Total: ${venta_total}")
    return venta_total


total = calcular(100, 200, 300)
iva = calcular_IVA(total)
ventaTotal(total, iva)
