numeros = tuple(map(float, input("Ingresa 4 números separados por comas: ").split(",")))
promedio = sum(numeros) / len(numeros)
print(f"Promedio: {promedio}, Máximo: {max(numeros)}, Mínimo: {min(numeros)}")
#Este fue el cambio que tuve que hacer -> se cambio int por float para permitir decimales

#Resumen de la respuesta de la IA:

#La IA convirtió la entrada en una tupla de números flotantes y calculó promedio, máximo y mínimo.
