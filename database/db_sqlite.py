import sqlite3

class SQLiteManager:
    def __init__(self, nombre_bd="clientes_gic.db"):
        # Encapsula el nombre de la base de datos
        self.__nombre_bd = nombre_bd
        self.crear_tabla() # Crea la tabla automáticamente al instanciar

    def _conectar(self):
        """Método privado para establecer la conexión a la BD."""
        return sqlite3.connect(self.__nombre_bd)

    def crear_tabla(self):
        """Crea la tabla de clientes si no existe."""
        query = """
        CREATE TABLE IF NOT EXISTS clientes (
            id_cliente INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            telefono TEXT,
            tipo_cliente TEXT NOT NULL
        )
        """
        try:
            with self._conectar() as conexion:
                cursor = conexion.cursor()
                cursor.execute(query)
                conexion.commit()
        except sqlite3.Error as e:
            print(f"Error al crear la tabla en SQLite: {e}")

    def guardar_cliente(self, id_cliente, nombre, email, telefono, tipo_cliente):
        """Inserta un nuevo cliente en la base de datos."""
        query = """
        INSERT INTO clientes (id_cliente, nombre, email, telefono, tipo_cliente) 
        VALUES (?, ?, ?, ?, ?)
        """
        try:
            with self._conectar() as conexion:
                cursor = conexion.cursor()
                cursor.execute(query, (id_cliente, nombre, email, telefono, tipo_cliente))
                conexion.commit()
                print(f"✅ Éxito: Cliente '{nombre}' guardado en la BD.")
        except sqlite3.IntegrityError:
            print(f"❌ Error: Ya existe un cliente con el ID {id_cliente} o el email '{email}'.")
        except sqlite3.Error as e:
            print(f"❌ Error de base de datos: {e}")

    def cargar_clientes(self):
        """Lee y devuelve todos los clientes de la base de datos."""
        query = "SELECT * FROM clientes"
        try:
            with self._conectar() as conexion:
                cursor = conexion.cursor()
                cursor.execute(query)
                filas = cursor.fetchall()
                return filas
        except sqlite3.Error as e:
            print(f"❌ Error al leer clientes: {e}")
            return []
        
    def eliminar_cliente(self, id_cliente):
        """Elimina un cliente de la base de datos por su ID."""
        query = "DELETE FROM clientes WHERE id_cliente = ?"
        try:
            with self._conectar() as conexion:
                cursor = conexion.cursor()
                cursor.execute(query, (id_cliente,))
                conexion.commit()
                return True
        except sqlite3.Error as e:
            print(f"❌ Error al eliminar cliente: {e}")
            return False

# PRUEBA DIRECTA DE SQLITE 
if __name__ == "__main__":
    print("=== PRUEBA DE CONEXIÓN Y PERSISTENCIA SQLITE ===")
    
    # 1. Crea el archivo 'clientes_gic.db' y la tabla.
    db = SQLiteManager()
    
    # 2. Datos de prueba
    print("\nGuardando clientes...")
    db.guardar_cliente(1, "Carlos López", "carlos@mail.com", "111222", "Regular")
    db.guardar_cliente(2, "María Gómez", "maria@mail.com", "333444", "Premium")
    
    # Intentamos guardar un duplicado para probar el manejo de errores (IntegrityError)
    print("\nIntentando guardar un duplicado...")
    db.guardar_cliente(1, "Carlos Copia", "carlos@mail.com", "000000", "Regular")
    
    # 3. Lectura de los datos guardados
    print("\nLeyendo base de datos...")
    clientes_guardados = db.cargar_clientes()
    
    for c in clientes_guardados:
        print(f"ID: {c[0]} | Nombre: {c[1]} | Email: {c[2]} | Tipo: {c[4]}")