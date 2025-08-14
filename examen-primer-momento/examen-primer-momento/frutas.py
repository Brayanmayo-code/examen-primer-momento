frutas = [input("Ingresa una fruta: ") for _ in range(5)]
frutas_mayus = [f.upper() for f in frutas]
frutas_ordenadas = sorted(frutas_mayus)
print(frutas_ordenadas)

with open("frutas.txt", "w") as archivo:
    for fruta in frutas_ordenadas:
        archivo.write(fruta + "\n")

#Resumen de la respuesta de la IA:
#La IA creó una lista con input(), la transformó a mayúsculas y la ordenó 
# y tuve que preguntarle como guardarlo en un archivo txt