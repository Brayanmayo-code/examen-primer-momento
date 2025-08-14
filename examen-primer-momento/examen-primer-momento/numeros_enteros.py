numeros = [12, 45, 67, 89, 23, 56, 78, 34, 90, 11]

for n in numeros:
    print(n)

print("Mayores a 50:", [n for n in numeros if n > 50])

numeros.append(3.14)
numeros.extend([2.71])
numeros.insert(3, 100.5)

numeros.remove(numeros[0])
numeros.pop()

print("Lista final:", numeros)
print("Cantidad de elementos:", len(numeros))

#Resumen de la respuesta de la IA:
# La IA creó una lista, la recorrió con for, filtró mayores a 50, añadió decimales, 
#insertó un valor, eliminó elementos y mostró la lista final