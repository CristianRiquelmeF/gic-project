
import re

class Cliente:
    def __init__(self, id_cliente, nombre, email, telefono):
        # Atributos encapsulados
        self.__id_cliente = id_cliente
        self.nombre = nombre  # Usa el setter con validación
        self.email = email    # Usa el setter con validación
        self.__telefono = telefono
        
    # --- GETTERS Y SETTERS ---
    
    @property
    def id_cliente(self):
        return self.__id_cliente
        
    @property
    def nombre(self):
        return self.__nombre
        
    @nombre.setter
    def nombre(self, valor):
        if not valor or len(valor.strip()) == 0:
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = valor.strip()

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, valor):
        # Validación básica de email
        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if re.match(patron, valor):
            self.__email = valor
        else:
            raise ValueError("Formato de email inválido.")

    # MÉTODOS DE NEGOCIO (POLIMORFISMO)
    
    def calcular_descuento(self, monto_compra):
        """
        Método base. Las subclases (Regular, Premium, Corporativo) 
        sobrescribirán este método para aplicar su propia lógica.
        """
        # Por defecto, un Cliente base no tiene descuento
        return 0.0

    # --- MÉTODOS ESPECIALES (Dunder Methods) ---
    
    def __str__(self):
        return f"Cliente [{self.__id_cliente}]: {self.__nombre} - {self.__email}"

    def __eq__(self, otro_cliente):
        # Dos clientes son iguales si tienen el mismo ID
        if isinstance(otro_cliente, Cliente):
            return self.__id_cliente == otro_cliente.id_cliente
        return False

# EJEMPLO PRÁCTICO DE INSTANCIACIÓN
if __name__ == "__main__":
    try:
        # Creación de cliente exitosa
        cliente1 = Cliente(1, "Ana Pérez", "ana.perez@email.com", "123456789")
        print("Instancia creada:")
        print(cliente1) # Llama automáticamente a __str__
        
        # Comprobamos el método base
        print(f"Descuento base para Ana: ${cliente1.calcular_descuento(1000)}")
        
    except ValueError as e:
        print(f"Error de validación: {e}")