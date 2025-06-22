# launch.py
import tkinter as tk
from app import Inventario
from PIL import Image, ImageTk

def main():
    root = tk.Tk()
    root.title("Inventario MEX - Versión Completa")
    
    # Configuración de tamaño (opcional)
    root.geometry("1000x700")
    
    # Cargar icono si existe
    try:
        imagen = ImageTk.PhotoImage(Image.open("imagenes/icono.png"))
        root.iconphoto(True, imagen)    
    except:
        print("Icono no encontrado, continuando sin él")
    
    # Iniciar aplicación con datos de prueba
    app = Inventario(root)
    
    # Datos de prueba DEMO (productos cerca de caducar)
    app.productos.extend([
        {'nombre': 'Leche Entera', 'cantidad': '15', 'precio': '25.50', 'caducidad': (datetime.now() + timedelta(days=3)).strftime("%d/%m/%Y"), 'codigo': 'LT-001'},
        {'nombre': 'Yogur Natural', 'cantidad': '20', 'precio': '18.00', 'caducidad': (datetime.now() + timedelta(days=7)).strftime("%d/%m/%Y"), 'codigo': 'YN-002'},
        {'nombre': 'Queso Fresco', 'cantidad': '8', 'precio': '95.00', 'caducidad': (datetime.now() + timedelta(days=10)).strftime("%d/%m/%Y"), 'codigo': 'QF-003'}
    ])
    
    root.mainloop()

if __name__ == "__main__":
    from datetime import datetime, timedelta
    main()