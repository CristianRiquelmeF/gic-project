
##############
import json

class FileManager:
    """Clase encargada de guardar y cargar datos en archivos JSON con manejo de errores."""
    
    @staticmethod
    def guardar_datos(ruta_archivo, datos):
        """Guarda una lista de diccionarios en un archivo JSON."""
        try:
            with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
                json.dump(datos, archivo, indent=4)
            print(f"Éxito: Datos guardados correctamente en '{ruta_archivo}'.")
            
        except PermissionError:
            print(f"Error crítico: No tienes permisos para escribir en el archivo '{ruta_archivo}'.")
        except TypeError:
            print("Error de formato: Los datos proporcionados no se pueden convertir a JSON.")
        except Exception as e:
            # Captura cualquier otro error inesperado
            print(f"Error inesperado al guardar el archivo: {e}")

    @staticmethod
    def cargar_datos(ruta_archivo):
        """Carga datos desde un archivo JSON."""
        try:
            with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
                print(f"Éxito: Datos cargados desde '{ruta_archivo}'.")
                return datos
                
        except FileNotFoundError:
            print(f"Aviso: El archivo '{ruta_archivo}' no existe. Se creará uno nuevo al guardar.")
            return []  # Retornamos una lista vacía para que el programa siga funcionando
        except json.JSONDecodeError:
            print(f"Error crítico: El archivo '{ruta_archivo}' está corrupto o no es un JSON válido.")
            return []
        except Exception as e:
            print(f"Error inesperado al leer el archivo: {e}")
            return []

# PRUEBA DE MANEJO DE ERRORES
if __name__ == "__main__":
    print("--- PRUEBA DE LECTURA DE ARCHIVO INEXISTENTE ---")
    # Forzamos un FileNotFoundError a propósito
    datos = FileManager.cargar_datos("archivo_que_no_existe.json")
    print(f"Datos devueltos: {datos}\n")