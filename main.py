import sys
import os


sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk
from ui.app_gui import VentanaPrincipal

def iniciar_sistema():
    """Punto de entrada principal de la aplicación GIC."""
    print("Iniciando el Gestor Inteligente de Clientes (GIC)...")
    print("Cargando base de datos e interfaz gráfica...")
    
    # Iniciamos la ventana de Tkinter
    root = tk.Tk()
    app = VentanaPrincipal(root)
    
    # Bucle principal que mantiene la app abierta
    root.mainloop()

if __name__ == "__main__":
    iniciar_sistema()