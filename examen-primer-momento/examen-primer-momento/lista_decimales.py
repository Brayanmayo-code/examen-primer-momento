decimales = [float(input(f"Decimal {i+1}: ")) for i in range(5)]
prom = sum(decimales) / len(decimales)
print(f"Promedio: {prom}, Mayor: {max(decimales)}, Menor: {min(decimales)}")
ordenada = sorted(decimales)
print("Ordenada:", ordenada)

#Resumen de la respuesta de la IA:
#La IA pidió 5 decimales, calculó estadísticas básicas y ordenó la lista sin modificar 
#la original.