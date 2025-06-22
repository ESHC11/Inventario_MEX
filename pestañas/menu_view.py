import tkinter as tk
from pestañas.caducidades_view import CaducidadesView

# class MenuView:
#     def __init__ (self, master, usuario, productos, logout_callback):
#         self.master = master
#         self.productos = productos
#         self.frame = tk.Frame(master)
#         self.frame.pack(expand=True)

#         #Interfaz del menú
#         tk.Label(self.frame, text=f"Bienvenido {usuario}!", font=("Italic", 20)).pack(pady=20)

#         #Botón para agregar produtos
#         from pestañas.add_productos_view import AddProductosView
#         tk.Button(self.frame, text="Agregar Productos", command=lambda: AddProductosView(tk.Toplevel(master), self.productos), width=20).pack(pady=10)

#         #Botón para ver stock
#         from pestañas.stock_view import StockView
#         tk.Button(
#             self.frame,
#             text="Ver Stock",
#             command=lambda: StockView(
#                 tk.Toplevel(master),
#                 self.productos,
#                 lambda: None),width=20).pack(pady=10)

#         #Botón para ver caducidades
#         tk.Button(self.frame,text="Ver Caducidades",command=lambda: CaducidadesView(
#         tk.Toplevel(self.master),
#         self.productos,
#         lambda:self.master.deiconify()), width=20).pack(pady=10)        

#         # Botón para cerrar sesión
#         tk.Button(
#             self.frame,
#             text="Cerrar sesión",
#             command=logout_callback,
#             width=20
#         ).pack(pady=10)

#     def destroy(self):
#         self.frame.destroy()    


class MenuView:
    def __init__(self, master, usuario, productos, logout_callback):
        self.master = master
        self.productos = productos
        self.frame = tk.Frame(master, bg="#f0f0f0")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Interfaz del menú
        tk.Label(
            self.frame, 
            text=f"¡Bienvenido {usuario}!", 
            font=("Arial", 16, "bold"), 
            bg="#f0f0f0"
        ).pack(pady=(0, 30))

        # Botones del menú
        buttons = [
            ("Agregar Productos", self._open_add_productos),
            ("Ver Stock", self._open_stock),
            ("Ver Caducidades", self._open_caducidades),
            ("Cerrar sesión", logout_callback)
        ]

        for text, command in buttons:
            tk.Button(
                self.frame,
                text=text,
                command=command,
                width=20,
                bg="#2196F3" if text != "Cerrar sesión" else "#f44336",
                fg="white",
                font=("Arial", 12)
            ).pack(pady=8)

    def _open_add_productos(self):
        from pestañas.add_productos_view import AddProductosView
        AddProductosView(tk.Toplevel(self.master), self.productos)

    def _open_stock(self):
        from pestañas.stock_view import StockView
        StockView(tk.Toplevel(self.master), self.productos, lambda: None)

    def _open_caducidades(self):
        CaducidadesView(
            tk.Toplevel(self.master),
            self.productos,
            lambda: self.master.deiconify()
        )

    def destroy(self):
        self.master.destroy()