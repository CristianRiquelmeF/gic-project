
####

# Importamos la clase base Cliente
from models.cliente import Cliente

# 1. HERENCIA: ClienteRegular hereda de Cliente
class ClienteRegular(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono):
        # Uso de super() para llamar al constructor de la clase padre
        super().__init__(id_cliente, nombre, email, telefono)
        self.descuento_base = 0.05  # 5% de descuento

    # POLIMORFISMO: Sobrescribimos el método
    def calcular_descuento(self, monto_compra):
        return monto_compra * self.descuento_base

    def __str__(self):
        return f"[Regular] {super().__str__()}"


# 2. HERENCIA: ClientePremium hereda de Cliente
class ClientePremium(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, puntos_fidelidad=0):
        # super() inicializa los atributos básicos
        super().__init__(id_cliente, nombre, email, telefono)
        # Atributos específicos de Premium
        self.puntos_fidelidad = puntos_fidelidad
        self.beneficios_extra = ["Envío gratis", "Soporte 24/7"]
        self.descuento_base = 0.15  # 15% de descuento

    def sumar_puntos(self, puntos):
        self.puntos_fidelidad += puntos

    # POLIMORFISMO: Comportamiento diferente para Premium
    def calcular_descuento(self, monto_compra):
        descuento = monto_compra * self.descuento_base
        # Lógica extra: si tiene más de 1000 puntos, le damos \$50 extra de descuento
        if self.puntos_fidelidad > 1000:
            descuento += 50
        return descuento

    def __str__(self):
        return f"[Premium] {super().__str__()} | Puntos: {self.puntos_fidelidad}"


# 3. HERENCIA: ClienteCorporativo hereda de Cliente
class ClienteCorporativo(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, nombre_empresa, cuit_rut):
        super().__init__(id_cliente, nombre, email, telefono)
        # Atributos específicos de Corporativo
        self.nombre_empresa = nombre_empresa
        self.cuit_rut = cuit_rut
        self.descuento_base = 0.20  # 20% de descuento por volumen

    # POLIMORFISMO: Comportamiento diferente para Corporativo
    def calcular_descuento(self, monto_compra):
        # Los corporativos solo tienen descuento si compran más de \$1000 (compras mayoristas)
        if monto_compra >= 1000:
            return monto_compra * self.descuento_base
        return 0.0

    def __str__(self):
        return f"[Corporativo] {super().__str__()} | Empresa: {self.nombre_empresa} (RUT: {self.cuit_rut})"
    