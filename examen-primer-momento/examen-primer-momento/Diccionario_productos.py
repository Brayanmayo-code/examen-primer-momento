inventario = {}
for _ in range(3):
    nombre = input("Producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))
    inventario[nombre] = (precio, cantidad)

for producto, (precio, cantidad) in inventario.items():
    print(f"{producto}: Precio = {precio}, Cantidad = {cantidad}")

total = sum(precio * cantidad for precio, cantidad in inventario.values())
print("Valor total del inventario:", total)
#Resumen de la respuesta de la IA:
#La IA pidió datos de productos, los almacenó en un diccionario y calculó el valor total del inventario.