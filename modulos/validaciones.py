
def obtener_edad():
    while True:
        entrada = input("Ingresa tu edad: ")
        if entrada.isdigit(): 
            return int(entrada)
        else:
            print("Error: Por favor, ingresa un número válido.") 


def categorizar_por_edad(edad):
    if edad >= 60:
        return "Adulto Mayor"
    elif edad >= 18:
        return "Adulto"
    elif edad > 0:
        return "Menor de edad"
    else:
        return "Edad no válida"