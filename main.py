from modulos.menu import mostrar_menu, pedir_opcion
from modulos.datos_basicos import capturar_usuario
from modulos.gestion_datos import agregar_usuario, obtener_todos
from modulos.funciones_utiles import imprimir_encabezado

def inicio():
    while True:
        mostrar_menu()
        opcion = pedir_opcion()

        if opcion == "1":
            imprimir_encabezado("Registro de Nuevo Usuario")
            datos = capturar_usuario()
            exito, mensaje = agregar_usuario(datos)
            print(f"\n>>> {mensaje}")

        elif opcion == "2":
            imprimir_encabezado("Lista de Usuarios")
            usuarios = obtener_todos()
            if not usuarios:
                print("No hay registros en el sistema.")
            else:
                for u in usuarios:
                    # Uso de f-string para el listado final
                    print(f"• {u['nombre']} | Edad: {u['edad']} | Cat: {u['categoria']}")

        elif opcion == "3":
            print("Cerrando sistema...")
            break

if __name__ == "__main__":
    inicio()