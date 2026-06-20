#clase que representa un cliente del restaurante
class Cliente:
    def __init__(self, nombre, cedula, telefono):
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono

    def __str__(self):
        return f"Nombre: {self.nombre} - CI: {self.cedula} - TLF: {self.telefono}"
         