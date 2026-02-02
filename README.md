# Sistema de Gestión de Datos - Proyecto Módulo 3

## 📝 Descripción del Proyecto
Este proyecto consiste en un **Sistema de Gestión de Productos/Usuarios** desarrollado en Python para un equipo de desarrollo de una empresa de tecnología. El objetivo principal es automatizar procesos internos mediante un sistema modular que permite la entrada, validación y manipulación de datos de manera eficiente.

El sistema permite manejar información de forma estructurada, aplicando conocimientos de lógica condicional, bucles, funciones y diversas estructuras de datos.

---

## 🚀 Funcionalidades
El sistema implementa los siguientes requerimientos técnicos:
* **Entrada y salida de datos:** Uso de `input()` para captura y `f-strings` con `print()` para visualización formateada.
* **Validación de entradas:** Mecanismos para evitar errores en los datos ingresados.
* **Estructuras de control:** Implementación de `if/elif/else` para toma de decisiones y bucles `for/while` para iteraciones.
* **Modularización:** Organización del código en múltiples archivos `.py` para mejorar la mantenibilidad.
* **Estructuras de datos:** Uso de listas para colecciones, diccionarios para pares clave-valor, tuplas para datos inmutables y sets para evitar duplicados.

---

## 📂 Estructura del Proyecto
El código está organizado de manera modular siguiendo las lecciones del curso:

```text
/
├── main.py                 # Punto de entrada principal del sistema.
├── README.md               # Documentación y detalles del proyecto.
└── modulos/                # Carpeta contenedora de la lógica modular.
    ├── __init__.py         # Define la carpeta como un paquete de Python.
    ├── datos_basicos.py    # Funciones para la carga inicial de datos.
    ├── validaciones.py     # Funciones de validación y reglas de negocio.
    ├── gestion_datos.py    # Manejo de listas, diccionarios y sets.
    ├── menu.py             # Lógica del menú iterativo.
    └── funciones_utiles.py # Funciones generales reutilizables.

```

## 🛠️ Cómo iniciar el proyecto

Para ejecutar este sistema correctamente, sigue estos pasos:

### 1. Preparación de la carpeta
Asegúrate de que todos los archivos estén organizados en una misma carpeta raíz con la siguiente estructura:
* El archivo `main.py` debe estar en la carpeta principal.
* La carpeta `modulos/` debe contener el archivo `__init__.py` y todos los scripts de lógica (`validaciones.py`, `datos_basicos.py`, etc.).

### 2. Ejecución desde la Terminal
1. Abre la terminal o consola de comandos (puedes usar la terminal integrada de **VS Code**).
2. Navega hasta la carpeta donde descargaste el proyecto.
3. Ejecuta el archivo principal con el siguiente comando:
   ```bash
   python main.py
   ```