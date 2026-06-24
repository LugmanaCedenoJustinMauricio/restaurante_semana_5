from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """Clase que administra las listas de productos y clientes."""
    
    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante = nombre_restaurante
        self.lista_productos: list[Producto] = []
        self.lista_clientes: list[Cliente] = []

    def agregar_producto(self, producto_nuevo: Producto):
        """Agrega un objeto Producto a la lista del restaurante."""
        self.lista_productos.append(producto_nuevo)

    def registrar_cliente(self, cliente_nuevo: Cliente):
        """Registra un objeto Cliente en la lista del restaurante."""
        self.lista_clientes.append(cliente_nuevo)

    def mostrar_menu(self):
        """Muestra todos los productos registrados iterando la lista."""
        print(f"\n--- Menú de {self.nombre_restaurante} ---")
        if not self.lista_productos:
            print("El menú está vacío.")
        else:
            for producto in self.lista_productos:
                print(producto)

    def mostrar_clientes(self):
        """Muestra todos los clientes registrados iterando la lista."""
        print(f"\n--- Clientes de {self.nombre_restaurante} ---")
        if not self.lista_clientes:
            print("No hay clientes registrados.")
        else:
            for cliente in self.lista_clientes:
                print(cliente) 