import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta

class AddProductosView:
    def __init__(self, master, productos):
        self.master = master
        self.productos = productos
        self.master.title("Agregar Producto")
        self.master.geometry("700x500")

        self.crear_interfaz()

    def crear_interfaz(self):
        """Crea todos los elementos de la interfaz"""    
        self.frame = tk.Frame(self.master)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        #Titulo
        tk.Label(self.frame, text="Agregar Nuevo Producto", font=("Arial", 16)).pack(pady=10)

        #Campos del formulario
        campos = [
            ("Nombre del Producto:", "entry_nombre"),
            ("Cantidad:", "entry_cantidad"),
            ("Precio:", "entry_precio"),
            ("Caducidad (DD/MM/AAAA):", "entry_caducidad"),
            ("Código de Producto:", "entry_codigo")
        ]

        tk.Label(self.frame, text="Nombre del Producto:").pack(anchor="w")
        self.entry_nombre = tk.Entry(self.frame)
        self.entry_nombre.pack(fill="x", pady=5)

        tk.Label(self.frame, text="Cantidad:").pack(anchor="w")
        self.entry_cantidad = tk.Entry(self.frame)
        self.entry_cantidad.pack(fill="x", pady=5)

        tk.Label(self.frame, text="Precio:").pack(anchor="w")
        self.entry_precio = tk.Entry(self.frame)
        self.entry_precio.pack(fill="x", pady=5)

        tk.Label(self.frame, text="Caducidad:").pack(anchor="w")
        self.entry_caducidad = tk.Entry(self.frame)
        self.entry_caducidad.pack(fill="x", pady=5)

        tk.Label(self.frame, text="Código:").pack(anchor="w")
        self.entry_codigo = tk.Entry(self.frame)
        self.entry_codigo.pack(fill="x", pady=5)

        #Botones
        tk.Button(self.frame, text="Guardar", command=self._guardar_producto, width=15).pack(side="left", padx=10)
        tk.Button(self.frame, text="Cancelar", command=self.master.destroy, width=15).pack(side="left", padx=10)

    def _guardar_producto(self):
        """Método para guardar el producto"""
        try:
            producto = {
                'nombre': self.entry_nombre.get(),
                'cantidad': int(self.entry_cantidad.get()),
                'precio': float(self.entry_precio.get()),
                'caducidad': self.entry_caducidad.get(),
                'codigo': self.entry_codigo.get()
            }

            self.productos.append(producto)
            messagebox.showinfo("Producto agregado correctamente")
            self.master.destroy()
        except ValueError:
            messagebox.showerror("Error", "Datos inválidos")
        try:
            datetime.strptime(producto['caducidad'], "%d/%m/%Y")
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Use DD/MM/AAAA")
        return    