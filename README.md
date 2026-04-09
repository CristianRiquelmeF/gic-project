# Gestor Inteligente de Clientes (GIC)


## Descripción del Proyecto
El **Gestor Inteligente de Clientes (GIC)** es una aplicación de escritorio modular y escalable desarrollada íntegramente en Python. Fue diseñada con el propósito de optimizar el sistema de gestión de clientes de una startup tecnológica, reemplazando el manejo manual de datos por una solución automatizada, segura y fácil de usar.

Este proyecto destaca por la aplicación rigurosa de los principios de la **Programación Orientada a Objetos (POO)**, garantizando un código limpio, mantenible y estructurado.

## Características Principales
* **Gestión Visual (GUI):** Interfaz gráfica intuitiva construida con Tkinter para registrar, visualizar y eliminar clientes.
* **Paradigma POO:** Implementación profunda de Encapsulación, Herencia y Polimorfismo.
* **Categorización de Clientes:** Soporte nativo para clientes de tipo `Regular`, `Premium` y `Corporativo`, cada uno con lógicas de negocio y cálculos de descuento independientes (Polimorfismo).
* **Persistencia de Datos:** Integración con base de datos **SQLite** (`sqlite3`) para almacenamiento local y seguro de la información.
* **Manejo de Errores:** Sistema robusto de validación de datos (ej. bloqueos al ingresar IDs no numéricos o correos inválidos) utilizando las excepciones estándar de Python.
* **Calidad de Código:** Cobertura de pruebas unitarias (`unittest`) para la lógica de negocio y validaciones.

## Ejecución en interfaz gráfica

Carga correcta

![alt text](image-1.png)

Error en tipo de valores ingresados

![alt text](image-2.png)

Eliminación de cliente

![alt text](image-3.png)

## Arquitectura y Estructura del Proyecto

El sistema está diseñado bajo una arquitectura modular:

```text
GIC_Project/
│
├── database/               # Capa de persistencia de datos
│   ├── __init__.py
│   ├── db_sqlite.py        # Conexión, creación de tabla y consultas SQL
│   └── file_manager.py     # Utilidad para manejo de archivos JSON con control de errores
│
├── models/                 # Capa de lógica de negocio (POO)
│   ├── __init__.py
│   ├── cliente.py          # Clase base (Encapsulación y getters/setters)
│   └── tipos_clientes.py   # Subclases (Herencia y Polimorfismo)
│
├── tests/                  # Capa de control de calidad
│   ├── __init__.py
│   └── test_clientes.py    # Pruebas unitarias de las clases
│
├── ui/                     # Capa de presentación (Frontend)
│   ├── __init__.py
│   └── app_gui.py          # Lógica visual de la ventana y eventos
│
├── main.py                 # Lanzador principal de la aplicación
└── modelo_uml.md           # Documentación arquitectónica (Diagrama de Clases)
```

## Instalación y Ejecución


1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/CristianRiquelmeF/gic-project.git
   cd gic-project
   ```

2. **Ejecutar la aplicación:**
   ```bash
   python main.py
   ```
   *(Esto abrirá automáticamente la interfaz gráfica y creará el archivo de la base de datos `clientes_gic.db` si no existe).*

## Pruebas Unitarias
El proyecto incluye un módulo de pruebas para asegurar la integridad del polimorfismo y las validaciones. Para ejecutar las pruebas, utiliza el siguiente comando en la terminal:
```bash
python tests/test_clientes.py
```
*Se espera como salida un `OK`, confirmando que todas las aserciones han sido superadas.*

Ejemplo de test correcto

![alt text](image-4.png)

---
*Desarrollado como proyecto de portafolio para demostrar competencias avanzadas en Python y Arquitectura de Software.*