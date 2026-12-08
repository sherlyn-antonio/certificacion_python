#solicitamos el dato cliente
cliente= input("Nombre:").strip()
#solicitando el dato cantidad
cantidad=int(input("Cantidad:"))
#solicitando el dato precio
precio=float(input("Precio por unidad:"))
#calculamos el subtotal
subtotal=precio*cantidad
#mostramos el subtotal
print(f"{cliente}|subtotal|{subtotal:.2f}")
