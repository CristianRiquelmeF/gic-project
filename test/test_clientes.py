import unittest
import sys
import os

# Truco para que encuentre la carpeta 'models' al darle Play
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Importamos las clases a testear
from models.cliente import Cliente
from models.tipos_clientes import ClienteRegular, ClientePremium, ClienteCorporativo

class TestGestorClientes(unittest.TestCase):

    # 1. Prueba de validación de datos (Manejo de Errores)
    def test_email_invalido_lanza_error(self):
        """Verifica que el sistema rechace correos mal escritos."""
        # Usamos assertRaises para confirmar que Python "grita" (lanza ValueError)
        with self.assertRaises(ValueError):
            # Intentamos crear un cliente con un email sin la arroba
            Cliente(1, "Pedro", "correo-malo.com", "12345")

    # 2. Prueba de creación y encapsulación
    def test_creacion_cliente_exitoso(self):
        """Verifica que un cliente se cree correctamente con datos válidos."""
        cliente = Cliente(2, "Ana Pérez", "ana@mail.com", "5555")
        self.assertEqual(cliente.nombre, "Ana Pérez")
        self.assertEqual(cliente.email, "ana@mail.com")

    # 3. Prueba de Polimorfismo: Cliente Regular (5% descuento)
    def test_descuento_cliente_regular(self):
        """Verifica el cálculo matemático para el Cliente Regular."""
        regular = ClienteRegular(3, "Luis", "luis@mail.com", "111")
        monto_compra = 1000.0
        # El 5% de 1000 es 50
        descuento = regular.calcular_descuento(monto_compra)
        self.assertEqual(descuento, 50.0)

    # 4. Prueba de Polimorfismo: Cliente Premium con bono extra
    def test_descuento_cliente_premium_con_bono(self):
        """Verifica el descuento Premium (15%) + bono de \$50 por fidelidad."""
        # Le damos 1500 puntos para que aplique el bono extra (+50)
        premium = ClientePremium(4, "Sofía", "sofi@mail.com", "222", puntos_fidelidad=1500)
        monto_compra = 1000.0
        
        # El 15% de 1000 es 150. Como tiene >1000 puntos, suma \$50. Total = 200
        descuento = premium.calcular_descuento(monto_compra)
        self.assertEqual(descuento, 200.0)

    # 5. Prueba de Polimorfismo: Cliente Corporativo
    def test_descuento_cliente_corporativo(self):
        """Verifica que el corporativo reciba 20% solo en compras mayores a \$1000."""
        corporativo = ClienteCorporativo(5, "Empresa SA", "emp@mail.com", "333", "Empresa SA", "123")
        
        # Compra pequeña (menor a 1000) -> Descuento debe ser 0
        self.assertEqual(corporativo.calcular_descuento(500), 0.0)
        
        # Compra grande (igual o mayor a 1000) -> Descuento debe ser 20% (200 de 1000)
        self.assertEqual(corporativo.calcular_descuento(1000), 200.0)

if __name__ == '__main__':
    # Esto ejecuta todas las pruebas automáticamente
    unittest.main()