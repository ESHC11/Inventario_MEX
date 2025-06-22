import tkinter as tk 
from tkinter import messagebox
from pestañas.login_view import LoginView
from PIL import Image, ImageTk

class Inventario:
    def __init__(self, master):
        self.master = master
        self.master.title("Inventario MEX")
        self.master.geometry("700x500")
        self.master.protocol("WM_DELETE_WINDOW", self.on_close)
        self.productos = []

        #Cargar ícono
        try:
            imagen = Image.open("imagenes/icono.png")
            icono = ImageTk.PhotoImage(imagen)
            master.iconphoto(True, icono)
            self.master._icon = icono
        except Exception as e:
            print("Error cargando ícono", e)

        #Mostar vista de login
        self.show_login_view()

    def on_close(self):
        """Maneja el cierre correcto de la aplicación"""    
        if messagebox.askokcancel("Salir", "¿Estás seguro de querer salir?"):
            self.master.destroy()


    def show_login_view(self):
        """Muestra la vista de login"""
        if not self.master.winfo_exists():
            return

        """Destruye la vista actual y muesta el login"""
        #Destruir la vista anterior si existe
        if hasattr(self, 'current_view'):
            self.current_view.destroy()

        #Crea nueva vista de login
        self.current_view = LoginView(self.master, self.iniciar_sesion) 
        # self.current_view.pack(expand=True, fill="both")

    def iniciar_sesion(self, usuario,contraseña):
        if not usuario or not contraseña:
            messagebox.showerror("Error", "Campos requeridos")
            return
        
        if not self.master.winfo_exists():
            return
        
        self.show_menu_view(usuario)

    def show_menu_view(self, usuario):
        if not self.master.winfo_exists():
            return

        self.current_view.destroy()

        from pestañas.menu_view import MenuView
        self.current_view = MenuView(self.master, usuario, self.productos, self.safe_logout) #Callback para logout       
        # self.current_view.pack(expand=True, fill="both")

    def safe_logout(self):
        """Cierra sesión y vuelve al login"""    
        if self.master.winfo_exists:
            messagebox.showinfo("Sesión cerrada correctamente")
        self.show_login_view()
