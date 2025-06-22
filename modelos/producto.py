from datetime import datetime, timedelta

class Producto:
    def __init__(self, nombre, cantidad, precio, caducidad, codigo):
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio
        self.caducidad = caducidad
        self.codigo = codigo

    def dias_para_caducar(self):
        try:
            fecha_cad = datetime.strptime(self.caducidad, "%d/%m/%Y").date()
            return (fecha_cad - datetime.now().date()).days
        except ValueError:
            return None

    def esta_proximo_a_caducar(self, dias_alerta=7):
        dias = self.dias_para_caducar()
        return dias is not None and 0 <= dias <= dias_alerta