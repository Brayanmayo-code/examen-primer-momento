lista = []

while True:
    print("\n1. Añadir\n2. Insertar\n3. Eliminar por valor\n4. Eliminar por índice\n5. Mostrar lista\n6. Salir")
    opcion = input("Opción: ")

    if opcion == "1":
        lista.append(float(input("Número: ")))
    elif opcion == "2":
        num = float(input("Número: "))
        pos = int(input("Posición: "))
        lista.insert(pos, num)
    elif opcion == "3":
        val = float(input("Valor a eliminar: "))
        if val in lista:
            lista.remove(val)
    elif opcion == "4":
        idx = int(input("Índice a eliminar: "))
        if 0 <= idx < len(lista):
            lista.pop(idx)
    elif opcion == "5":
        print("Lista:", lista)
    elif opcion == "6":
        break
    else:
        print("Opción inválida.")

#Resumen de la respuesta de la IA:
#La IA creó un menú interactivo con opciones para modificar una lista de números
