#clase que administra los rpoductos y clientes
class Restaurante:
    def __init__(self):
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_clientes(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\n ===PRODUCTOS===")
        
        for producto in self.productos:
            print(producto)

    def mostrar_cliente(self):
        print("\n ===CLIENTES===")
       
        for cliente in self.clientes:
            print(cliente)
