def agregar_producto(inventario, producto, cantidad):
    if producto in inventario:
        print(f"El producto {producto} ya existe")
        inventario[producto] += cantidad
        print("Cantidad actualizada")
    else:
        inventario[producto] = cantidad
        print(f"Producto {producto} agregado")
def mostrar_inventario(inventario):
    for producto, cantidad in inventario.items():
        print(f"{producto} {cantidad}")
    print(f"Total de productos: {len(inventario)}")
def buscar_producto(inventario, producto):
    if producto in inventario:
        print(f"Cantidad disponible: {inventario[producto]}")
    else:
        print("El producto no existe en el inventario")
def total_productos(inventario):
    total = 0
    for cantidad in inventario.values():
        total += cantidad
    print("Total:", total)
inventario = {
    "Laptop": 15,
    "Mouse": 50,
    "Teclado": 30,
    "Monitor": 8,
    "Audífonos": 25,
    "Webcam": 12
}
mostrar_inventario(inventario)
agregar_producto(inventario, "Impresora", 10)
buscar_producto(inventario, "Laptop")
buscar_producto(inventario, "Tablet")
total_productos(inventario)