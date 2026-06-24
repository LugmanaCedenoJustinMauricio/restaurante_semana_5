class Cliente:
    """Clase que representa a un cliente registrado en el sistema del restaurante."""
    
    def __init__(self, nombre_completo: str, identificacion: int, correo_electronico: str, es_frecuente: bool):
        self.nombre_completo = nombre_completo
        self.identificacion = identificacion
        self.correo_electronico = correo_electronico
        self.es_frecuente = es_frecuente

    def __str__(self) -> str:
        tipo_cliente = "Frecuente" if self.es_frecuente else "Ocasional"
        return f"Cliente: {self.nombre_completo} | ID: {self.identificacion} | Correo: {self.correo_electronico} | Tipo: {tipo_cliente}"