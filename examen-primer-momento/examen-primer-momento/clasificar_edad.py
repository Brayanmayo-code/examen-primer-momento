def clasificar_edad(edad: int) -> str:
    if edad < 0:
        return "Edad inválida"
    elif edad < 12:
        return "Niño"
    elif 12 <= edad <= 17:
        return "Adolescente"
    elif 18 <= edad <= 64:
        return "Adulto"
    else:
        return "Adulto mayor"

#aca lo tuve que corregir porque me lo dio dentro de la funcion
edad_usuario = int(input("Ingrese su edad: "))
resultado = clasificar_edad(edad_usuario)
print(f"Clasificación: {resultado}")

    #Resumen de la respuesta de la IA:
    #La IA generó una función que evalúa la edad y devuelve una categoría según el rango.
    #Incluye validación para edades negativas.
    