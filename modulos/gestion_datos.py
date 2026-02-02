
usuarios_registrados = [] 
nombres_unicos = set() 

def agregar_usuario(usuario_dict):
    nombre = usuario_dict['nombre']
    
    if nombre in nombres_unicos:
        return False, f"El usuario {nombre} ya existe."
    
    usuarios_registrados.append(usuario_dict)
    nombres_unicos.add(nombre)
    return True, "Usuario registrado con éxito."

def obtener_todos():
    return usuarios_registrados