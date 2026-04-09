# Modelo UML - Gestor Inteligente de Clientes (GIC)

A continuación se presenta el diagrama de clases del sistema, detallando la herencia, polimorfismo y composición de la plataforma final implementada.
(click en Open Preview en archivo .md para visualizar )

```mermaid
classDiagram
    %% Relaciones de Composición
    VentanaPrincipal *-- SQLiteManager : Composición
    
    %% Relaciones de Herencia
    Cliente <|-- ClienteRegular : Herencia
    Cliente <|-- ClientePremium : Herencia
    Cliente <|-- ClienteCorporativo : Herencia

    class Cliente {
        <<Clase Base / Abstracta>>
        -_id_cliente: int
        -_nombre: str
        -_email: str
        -_telefono: str
        +get_nombre() str
        +set_nombre(nombre)
        +get_email() str
        +set_email(email)
        +calcular_descuento()* float
        +__str__() str
        +__eq__(otro_cliente) bool
    }

    class ClienteRegular {
        -descuento_base: float
        +calcular_descuento() float
    }

    class ClientePremium {
        -puntos_fidelidad: int
        -beneficios_extra: list
        -descuento_base: float
        +sumar_puntos(puntos)
        +calcular_descuento() float
    }

    class ClienteCorporativo {
        -nombre_empresa: str
        -cuit_rut: str
        -descuento_base: float
        +calcular_descuento() float
    }

    class VentanaPrincipal {
        -root: Tk
        -db: SQLiteManager
        +crear_formulario()
        +crear_tabla()
        +guardar_cliente()
        +eliminar_cliente()
        +actualizar_tabla()
        +limpiar_formulario()
    }

    class SQLiteManager {
        -__nombre_bd: str
        -_conectar() Connection
        +crear_tabla()
        +guardar_cliente(id, nombre, email, telf, tipo)
        +cargar_clientes() list
        +eliminar_cliente(id) bool
    }

    class FileManager {
        <<Utility>>
        +guardar_datos(ruta, datos)$
        +cargar_datos(ruta)$ list
    }
```