import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime, timedelta

class CaducidadesView:
    def __init__(self, master, productos, back_callback):
        self.master = master
        self.productos = productos
        self.back_callback = back_callback

        self.frame = tk.Frame(master)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        self._crear_interfaz()
        self._verificar_caducidades()

    def _crear_interfaz(self):
        """Crea la interfaz gráfica"""
        # Título
        tk.Label(
            self.frame,
            text="Productos por Caducar",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        # Treeview para mostrar productos
        self.tree = ttk.Treeview(
            self.frame,
            columns=("nombre", "cantidad", "fecha", "dias_restantes"),
            show="headings",
            height=10
        )
        
        # Configurar columnas
        self.tree.heading("nombre", text="Producto")
        self.tree.heading("cantidad", text="Cantidad")
        self.tree.heading("fecha", text="Fecha Caducidad")
        self.tree.heading("dias_restantes", text="Días Restantes")
        
        self.tree.column("nombre", width=150)
        self.tree.column("cantidad", width=80, anchor="center")
        self.tree.column("fecha", width=100, anchor="center")
        self.tree.column("dias_restantes", width=100, anchor="center")
        
        self.tree.pack(fill="both", expand=True, pady=10)
 
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Botón de regreso
        tk.Button(
            self.frame,
            text="Regresar",
            command=self.regresar,
            width=15
        ).pack(pady=10)

    def regresar(self):
        """Maneja el regreso al menú"""
        self.master.destroy()
        if callable(self.back_callback):
            self.back_callback()    
        

    def _verificar_caducidades(self):
        """Verifica productos próximos a caducar"""
        hoy = datetime.now().date()
        umbral_alerta = hoy + timedelta(days=7)
        
        for producto in self.productos:
            try:
                fecha_cad = datetime.strptime(producto['caducidad'], "%d/%m/%Y").date()
                dias_restantes = (fecha_cad - hoy).days
                
                if 0 <= dias_restantes <= 30:  # Mostrar productos que caducan en los próximos 30 días
                    self.tree.insert("", "end", values=(
                        producto['nombre'],
                        producto['cantidad'],
                        producto['caducidad'],
                        dias_restantes if dias_restantes >= 0 else "CADUCADO"
                    ))
                    
                    # Alerta 7 días antes
                    if dias_restantes == 7:
                        self._mostrar_alerta(producto)
                        
            except ValueError:
                continue

    def _mostrar_alerta(self, producto):
        """Muestra alerta de caducidad próxima"""
        messagebox.showwarning(
            "Alerta de Caducidad",
            f"⚠️ El producto {producto['nombre']} caduca el {producto['caducidad']}\n"
            f"Cantidad en stock: {producto['cantidad']}"
        )

    def destroy(self):
        self.master.destroy()