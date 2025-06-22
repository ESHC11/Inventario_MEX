import tkinter as tk
from app import Inventario


# #Interfaz de usuario 
# class Inventario:
#     def __init__ (self, master):
#         self.master = master
#         master.title("Inventario MEX")
#         master.geometry("600x400")
#         self.productos = []

#         self.label = tk.Label(master=master, text="Inventario MEX", font=("Italic", 15))
#         self.label.pack(pady=10)

# #Lobby de usuario
#         self.label_Usuario = tk.Label(master=master, text="Usuario:")
#         self.label_Usuario.pack(pady=2)
#         self.entry_Usuario = tk.Entry(master=master)
#         self.entry_Usuario.pack(pady=2)
# #Contraseña de usuario
#         self.label_Contraseña = tk.Label(master=master, text="Contraseña:")
#         self.label_Contraseña.pack(pady=2)
#         self.entry_Contraseña = tk.Entry(master=master, show="*")
#         self.entry_Contraseña.pack(pady=2)

# #Opción para ver la contraseña
#         self.ver_Contraseña = tk.Checkbutton(master, text="Ver contraseña", command=self.toggle_password)
#         self.ver_Contraseña.pack(pady=2)
# #Botón para iniciar sesión
#         self.boton_Inicio = tk.Button(master=master, text="Iniciar sesión", command=self.iniciar_sesion)
#         self.boton_Inicio.pack(pady=10)

#         self.label = tk.Label(master, text="")
#         self.label.pack(pady=5)

#     def toggle_password(self):
# #Cambia el estado de visibilidad de la contraseña.
#          #si esta visible(""), lo oculta.
#         if self.entry_Contraseña.cget("show") == "":
#             self.entry_Contraseña.config(show="*")
#          #Si esta oculto ("*"), lo muestra. 
#         else:  
#             self.entry_Contraseña.config(show="")
    
#     def iniciar_sesion(self):
#         usuario = self.entry_Usuario.get()
#         contraseña = self.entry_Contraseña.get()
#       #Creación de nueva ventana uwu  
#         self.n_ventana = tk.Toplevel(self.master)
#         self.n_ventana.title(f"Inventario MEX")
#         self.n_ventana.geometry("700x500")
        
#         self.master.withdraw()  # Oculta la ventana principal

#         etiqueta = tk.Label(self.n_ventana, text=f"Bienvenido {usuario}!", font=("Italic", 20))
#         etiqueta.pack(pady=3)

#         tk.Label(self.n_ventana, text="Seleccione una opción:", font=("Italic", 15)).place(x=250, y=50)
# #Botones del sistema - 1.-Agregar productos
#         tk.Button(self.n_ventana, text="Agregar Producto", command=self.agregar_producto, width=20).place(x=150, y=150)
#         tk.Button(self.n_ventana, text="Ver Stock", command=self.ver_producto).place(x=400, y=150)
#     def agregar_producto(self, expand=True, fill="both"):
#         self.n_ventana2 = tk.Toplevel(self.master)
#         self.n_ventana2.title("Agregar Producto")
#         self.n_ventana2.geometry("700x500")
        
#         self.n_ventana.withdraw()  # Oculta la ventana anterior

#         etiqueta = tk.Label(self.n_ventana2, text="Agregar Producto", font=("Italic", 20))
#         etiqueta.pack(expand=True, fill="both", padx=5, pady=5)
#         formulario = tk.Frame(self.n_ventana2, bg="lightgray", padx=6, pady=20)
#         formulario.pack(padx=5, pady=5)

#         #Entrada de nombre del producto
#         self.label_Product = tk.Label(formulario, text="Nombre del Producto:")
#         self.label_Product.pack(anchor="w", padx=5, pady=5)
#         self.entry_Product = tk.Entry(formulario, width=30)
#         self.entry_Product.pack(padx=5, pady=5, fill="both")
#         #Entrada de cantidad del producto
#         self.label_Cantidad = tk.Label(formulario, text="Cantidad:")
#         self.label_Cantidad.pack(anchor="w", padx=5, pady=5)
#         self.entry_Cantidad = tk.Entry(formulario, width=30)
#         self.entry_Cantidad.pack(padx=5, pady=5, fill="both")
#         #Entrada de precio del producto
#         self.label_Precio = tk.Label(formulario, text="Precio:")
#         self.label_Precio.pack(anchor="w", padx=5, pady=5)
#         self.entry_Precio = tk.Entry(formulario, width=30)
#         self.entry_Precio.pack(padx=5, pady=5, fill="both")
#         #Entrada de fecha de caducidad del producto
#         self.label_Fecha = tk.Label(formulario, text="Fecha de Caducidad (DD/MM/AAAA):")
#         self.label_Fecha.pack(anchor="w", padx=5, pady=5)
#         self.entry_Fecha = tk.Entry(formulario, width=30)
#         self.entry_Fecha.pack(padx=5, pady=5, fill="both")
#         #Entrada de código del producto
#         self.label_Codigo = tk.Label(formulario, text="Código del Producto:")
#         self.label_Codigo.pack(anchor="w", padx=5, pady=5)
#         self.entry_Codigo = tk.Entry(formulario, width=30)
#         self.entry_Codigo.pack(padx=5, pady=5, fill="both")
#         #Botón para guardar
#         self.boton_Guardar = tk.Button(self.n_ventana2, width=15, text="Guardar")
#         self.boton_Guardar.pack(pady=10, padx=10, fill="both")
#         #Botón para regresar a la página anterior
#         self.boton_Regresar = tk.Button(self.n_ventana2, width=15, text="Regresar", command=self.regresar)
#         self.boton_Regresar.pack(pady=10, padx=10, fill="both")

#     def regresar(self):
#         self.n_ventana.deiconify()
#         self.n_ventana2.destroy()

# # Botón 2.-Ver Stock        
        
# # 2.- Lista de productos
#     def ver_producto(self):
#         self.label_Product = tk.Label( text="Productos:")
#         self.label_Product.pack(pady=5)
#         self.lista_Product = tk.Listbox( width=50, height=10)
#         self.lista_Product.pack(pady=3)

        


if __name__ == "__Ventana_principal__":
        ventana = tk.Tk()
        inventario = Inventario(ventana)
        ventana.mainloop()