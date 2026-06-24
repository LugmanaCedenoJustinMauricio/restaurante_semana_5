# main.py: Punto de arranque del programa
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    # 1. Crear el objeto del servicio principal
    mi_restaurante = Restaurante(nombre_restaurante="Sabor Amazónico")

    # 2. Crear al menos dos objetos de cada modelo con los 4 tipos de datos
    producto_1 = Producto(nombre="Churrasco", precio=5.50, calorias=850, disponible=True)
    producto_2 = Producto(nombre="Jugo de Naranjilla", precio=1.50, calorias=120, disponible=True)
    producto_3 = Producto(nombre="Sopa de Mariscos", precio=7.00, calorias=600, disponible=False)

    cliente_1 = Cliente(nombre_completo="Carlos Mina", identificacion=1700000001, correo_electronico="carlos.m@email.com", es_frecuente=True)
    cliente_2 = Cliente(nombre_completo="Ana Ruiz", identificacion=1700000002, correo_electronico="ana.r@email.com", es_frecuente=False)

    # 3. Agregar los objetos creados a las listas administradas por el servicio
    mi_restaurante.agregar_producto(producto_1)
    mi_restaurante.agregar_producto(producto_2)
    mi_restaurante.agregar_producto(producto_3)
    
    mi_restaurante.registrar_cliente(cliente_1)
    mi_restaurante.registrar_cliente(cliente_2)

    # 4. Mostrar la información registrada de forma organizada en consola
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()