# Lista de productos
productos = [
    {'id': 1, 'nombre': 'iPhone 15', 'marca': 'Apple', 'categoria': 'Smartphone', 'precio': 999.99, 'stock': 10, 'disponible': True},
    {'id': 2, 'nombre': 'Samsung Galaxy S24', 'marca': 'Samsung', 'categoria': 'Smartphone', 'precio': 899.99, 'stock': 8, 'disponible': True},
    {'id': 3, 'nombre': 'MacBook Air M3', 'marca': 'Apple', 'categoria': 'Laptop', 'precio': 1299.99, 'stock': 5, 'disponible': True},
    {'id': 4, 'nombre': 'Dell XPS 13', 'marca': 'Dell', 'categoria': 'Laptop', 'precio': 1199.99, 'stock': 0, 'disponible': False},
    {'id': 5, 'nombre': 'Sony WH-1000XM5', 'marca': 'Sony', 'categoria': 'Audífonos', 'precio': 399.99, 'stock': 15, 'disponible': True}
]


#Buscar producto por nombre
def buscar_por_nombre(lista, nombre):
    for producto in lista:
        if producto['nombre'].lower() == nombre.lower():  # Ignora mayúsculas/minúsculas
            return producto
    return None

#Buscar producto por ID
def buscar_por_id(lista, id_producto):
    for producto in lista:
        if producto['id'] == id_producto:
            return producto
    return None

#Buscar productos por categoriia
def buscar_por_categoria(lista, categoria):
    encontrados = []
    for producto in lista:
        if producto['categoria'].lower() == categoria.lower():
            encontrados.append(producto)
    return encontrados

#Pruebas
print(" Buscar por nombre:")
print(buscar_por_nombre(productos, "MacBook Air M3"))

print("\n Buscar por ID:")
print(buscar_por_id(productos, 2))

print("\n Buscar por categoría:")
print(buscar_por_categoria(productos, "Laptop"))


#readme 

#Este programa usa búsqueda lineal para encontrar productos dentro de una lista
#Cada producto es un diccionario con varios datos como nombre, marca, precio, etc

#buscar_por_nombre(lista, nombre)
#Recorre todos los productos y compara su nombre
#Si lo encuentra devuelve el producto
#Si no devuelve None

#buscar_por_id(lista, id_producto)
#Busca el producto con el ID indicado
#Devuelve el producto si existe o None si no

#buscar_por_categoria(lista, categoria)
#Devuelve una lista de todos los productos que tengan lamisma categoria (porejemplo “Laptop” o “Smartphone”)
