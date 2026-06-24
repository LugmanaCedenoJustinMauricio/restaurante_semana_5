class Producto:
    """Clase que representa un producto del restaurante (plato o bebida)."""
    
    def __init__(self, nombre: str, precio: float, calorias: int, disponible: bool):
        self.nombre = nombre
        self.precio = precio
        self.calorias = calorias
        self.disponible = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Agotado"
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Calorías: {self.calorias} kcal | Estado: {estado}"