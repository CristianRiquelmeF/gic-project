import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Interfaz gráfica para probar la aplicación (gestionada con IA Gemini)

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from database.db_sqlite import SQLiteManager

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor Inteligente de Clientes (GIC)")
        self.root.geometry("650x450")
        
        # Conexión a la base de datos
        self.db = SQLiteManager()

        self.crear_formulario()
        self.crear_tabla()
        self.actualizar_tabla()

    def crear_formulario(self):
        """Crea los campos de texto y botones."""
        frame_form = tk.LabelFrame(self.root, text="Registro de Cliente", padx=10, pady=10)
        frame_form.pack(fill="x", padx=10, pady=10)

        # Labels y Entradas
        tk.Label(frame_form, text="ID:").grid(row=0, column=0, sticky="w")
        self.entrada_id = tk.Entry(frame_form, width=10)
        self.entrada_id.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Nombre:").grid(row=0, column=2, sticky="w")
        self.entrada_nombre = tk.Entry(frame_form, width=25)
        self.entrada_nombre.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(frame_form, text="Email:").grid(row=1, column=0, sticky="w")
        self.entrada_email = tk.Entry(frame_form, width=20)
        self.entrada_email.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Tipo:").grid(row=1, column=2, sticky="w")
        self.combo_tipo = ttk.Combobox(frame_form, values=["Regular", "Premium", "Corporativo"], width=22)
        self.combo_tipo.grid(row=1, column=3, padx=5, pady=5)
        self.combo_tipo.current(0) 

        # --- BOTONES ACTUALIZADOS ---
        # Botón Guardar
        btn_guardar = tk.Button(frame_form, text="Guardar Cliente", bg="lightblue", command=self.guardar_cliente)
        btn_guardar.grid(row=2, column=0, columnspan=2, pady=10)

        # Botón Eliminar
        btn_eliminar = tk.Button(frame_form, text="Eliminar Seleccionado", bg="lightcoral", fg="black", command=self.eliminar_cliente)
        btn_eliminar.grid(row=2, column=2, columnspan=2, pady=10)

    def crear_tabla(self):
        """Crea la tabla donde se mostrarán los clientes."""
        frame_tabla = tk.Frame(self.root)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        columnas = ("ID", "Nombre", "Email", "Tipo")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=150)

        self.tabla.pack(fill="both", expand=True)

    def guardar_cliente(self):
        """Captura los datos, valida y guarda en la BD."""
        id_str = self.entrada_id.get()
        nombre = self.entrada_nombre.get()
        email = self.entrada_email.get()
        tipo = self.combo_tipo.get()

        if not id_str or not nombre or not email:
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
            return

        try:
            id_cliente = int(id_str)
        except ValueError:
            messagebox.showerror("Error", "El ID debe ser un número entero.")
            return

        try:
            self.db.guardar_cliente(id_cliente, nombre, email, "", tipo)
            messagebox.showinfo("Éxito", "Cliente guardado correctamente.")
            self.limpiar_formulario()
            self.actualizar_tabla()
        except Exception as e:
            messagebox.showerror("Error en BD", f"No se pudo guardar: {e}")

    def eliminar_cliente(self):
        """Elimina el cliente seleccionado en la tabla."""
        # 1. Obtener la fila seleccionada
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Por favor, haga clic en un cliente de la tabla para eliminarlo.")
            return

        # 2. Extraer el ID de esa fila
        item = self.tabla.item(seleccion)
        id_cliente = item['values'][0]
        nombre_cliente = item['values'][1]

        # 3. Pedir confirmación al usuario (Validación de seguridad)
        respuesta = messagebox.askyesno("Confirmar Eliminación", f"¿Está seguro que desea eliminar a {nombre_cliente} (ID: {id_cliente})?")
        
        if respuesta:
            # 4. Borrar de SQLite y actualizar pantalla
            exito = self.db.eliminar_cliente(id_cliente)
            if exito:
                messagebox.showinfo("Éxito", "Cliente eliminado correctamente.")
                self.actualizar_tabla()
            else:
                messagebox.showerror("Error", "Hubo un problema al eliminar el cliente de la base de datos.")

    def actualizar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        
        clientes = self.db.cargar_clientes()
        for c in clientes:
            self.tabla.insert("", "end", values=(c[0], c[1], c[2], c[4]))

    def limpiar_formulario(self):
        self.entrada_id.delete(0, tk.END)
        self.entrada_nombre.delete(0, tk.END)
        self.entrada_email.delete(0, tk.END)
        self.combo_tipo.current(0)


if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaPrincipal(root)
    root.mainloop()