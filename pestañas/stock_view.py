import tkinter as tk
from tkinter import ttk

class StockView:
    def __init__(self, master, productos, back_callback):
        self.master = master
        self.productos = productos
        self.back_callback = back_callback
        self.frame = tk.Frame(master)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        #Título 
        tk.Label(self.frame, text="Inventario de Productos", font=("Arial", 16)).pack(pady=10)

        #Treeview para mostar los productos
        self.tree = ttk.Treeview(self.frame, columns=("nombre", "cantidad", "precio", "caducidad", "codigo"),show="headings", height=10)

        style = ttk.Style()
        style.configure("Treeview.Heading", font=('Arial', 10, 'bold'))
        style.configure("Treeview", rowheight=25)

        # Añadir scrollbar
        scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)

        #Configurar columnas
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("cantidad", text="Cantidad")
        self.tree.heading("precio", text="Precio")
        self.tree.heading("caducidad", text="Caducidad")
        self.tree.heading("codigo", text="Código")

        self.tree.pack(fill="both", expand=True, pady=10)

        #Bóton de regreso
        tk.Button(self.frame, text="Regresar", command=self.regresar, width=15).pack(pady=10)


        #Cargar datos
        self.actualizar_lista()

    def actualizar_lista(self):
        """Actualiza la lista de productos"""    
        #Limpiar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)

        #Insertar productos 
        for producto in self.productos:
            self.tree.insert("", "end", values=(
                producto.get("nombre", ""),
                producto.get("cantidad", ""),
                producto.get("precio", ""),
                producto.get("caducidad", ""),
                producto.get("codigo", ""),
            ))   

    def regresar(self):
        """Maneja el regreso al menú"""
        self.master.destroy()
        if callable(self.back_callback):
            self.back_callback()          

    def destroy(self):
        self.master.destroy()        