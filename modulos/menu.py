def mostrar_menu():
    print("\n" + "="*30)
    print(f"{'SISTEMA DE GESTIÓN':^30}")
    print("="*30)
    print("1. Registrar Usuario")
    print("2. Listar Usuarios")
    print("3. Salir")
    print("="*30)

def pedir_opcion():
    return input("Seleccione una opción: ")