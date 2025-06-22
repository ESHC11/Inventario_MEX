import tkinter as tk

class LoginView:
    def __init__(self, master, login_callback):
        self.master = master
        self.frame = tk.Frame(master, bg="#f0f0f0")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Interfaz de login
        tk.Label(
            self.frame, 
            text="Inventario MEX", 
            font=("Arial", 18, "bold"), 
            bg="#f0f0f0"
        ).pack(pady=(0, 20))

        #Campos de usuario y contraseña
        tk.Label(self.frame, text="Usuario:").pack()
        self.entry_usuario = tk.Entry(self.frame)
        self.entry_usuario.pack(pady=5)

        tk.Label(self.frame, text="Contraseña:").pack()
        self.entry_password = tk.Entry(self.frame, show="*")
        self.entry_password.pack(pady=5)

        # Checkbox para mostrar la contraseña
        self.show_pass = tk.IntVar()
        tk.Checkbutton(
            self.frame, 
            text="Mostrar contraseña", 
            variable=self.show_pass, 
            command=self.toggle_password,
            bg="#f0f0f0",
            activebackground="#f0f0f0"
        ).pack(pady=(0, 10))

        # Botón de login
        tk.Button(
            self.frame, 
            text="Iniciar sesión", 
            command=lambda: login_callback(self.entry_usuario.get(), self.entry_password.get()),
            bg="#4CAF50", 
            fg="white",
            width=15
        ).pack(pady=10)

        # Etiqueta para errores
        self.lbl_error = tk.Label(self.frame, text="", fg="red", bg="#f0f0f0")
        self.lbl_error.pack()

    def _create_entry(self, label_text, entry_var, show=""):
        """Helper para crear campos de entrada."""
        tk.Label(
            self.frame, 
            text=label_text, 
            bg="#f0f0f0"
        ).pack(anchor="w", padx=20)
        entry_var = tk.Entry(
            self.frame, 
            show=show,
            font=("Arial", 12)
        )
        entry_var.pack(fill="x", padx=20, pady=(0, 10))
        return entry_var

    def toggle_password(self):
        """Alterna la visibilidad de la contraseña."""
        show = "" if self.show_pass.get() else "*"
        self.entry_password.config(show=show)

    def show_error(self, message):
        """Muestra un mensaje de error."""
        self.lbl_error.config(text=message)

    def destroy(self):
        self.frame.destroy()