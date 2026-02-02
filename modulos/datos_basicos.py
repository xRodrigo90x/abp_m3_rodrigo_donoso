from modulos.validaciones import obtener_edad, categorizar_por_edad

def capturar_usuario():
    nombre = input("Ingresa tu nombre: ")
    edad = obtener_edad() 
    
    categoria = categorizar_por_edad(edad)
    
    return {
        "nombre": nombre, 
        "edad": edad, 
        "categoria": categoria
    }