# Lista de productos
productos = [
    {'id': 1, 'nombre': 'iPhone 15', 'marca': 'Apple', 'categoria': 'Smartphone', 'precio': 999.99, 'stock': 10, 'disponible': True},
    {'id': 2, 'nombre': 'Samsung Galaxy S24', 'marca': 'Samsung', 'categoria': 'Smartphone', 'precio': 899.99, 'stock': 8, 'disponible': True},
    {'id': 3, 'nombre': 'MacBook Air M3', 'marca': 'Apple', 'categoria': 'Laptop', 'precio': 1299.99, 'stock': 5, 'disponible': True},
    {'id': 4, 'nombre': 'Dell XPS 13', 'marca': 'Dell', 'categoria': 'Laptop', 'precio': 1199.99, 'stock': 0, 'disponible': False},
    {'id': 5, 'nombre': 'Sony WH-1000XM5', 'marca': 'Sony', 'categoria': 'Audífonos', 'precio': 399.99, 'stock': 15, 'disponible': True}
]


#1 Buscar productos disponibles (stock > 0)
def buscar_disponibles(lista):
    disponibles = []
    for producto in lista:
        if producto['stock'] > 0:
            disponibles.append(producto)
    return disponibles


#2 Buscar productos por rango de precios
def buscar_por_rango_precio(lista, minimo, maximo):
    resultados = []
    for producto in lista:
        if minimo <= producto['precio'] <= maximo:
            resultados.append(producto)
    return resultados


#3 Buscar productos de una marca especifica
def buscar_por_marca(lista, marca):
    resultados = []
    for producto in lista:
        if producto['marca'].lower() == marca.lower():
            resultados.append(producto)
    return resultados


#4 Contar productos en una categoria
def contar_por_categoria(lista, categoria):
    contador = 0
    for producto in lista:
        if producto['categoria'].lower() == categoria.lower():
            contador += 1
    return contador


#Pruebas
print(" Productos disponibles:")
print(buscar_disponibles(productos))

print("\n Productos entre $500 y $1000:")
print(buscar_por_rango_precio(productos, 500, 1000))

print("\n Productos de marca Apple:")
print(buscar_por_marca(productos, "Apple"))

print("\n Cantidad de productos en categoría 'Laptop':")
print(contar_por_categoria(productos, "Laptop"))


#readme 
#Este programa realiza busquedas con condiciones dentro de una lista de productos
#Usa el metodo de busqueda lineal revisando uno por uno para ver si cumple con la condicin

#buscar_disponibles(lista)
#Devuelve todos los productos que tienen stock mayor a 0

#buscar_por_rango_precio(lista, minimo, maximo)
#Busca productos con precios entre un valor minimo y maximo

#buscar_por_marca(lista marca)
#Devuelve todos los productos que pertenecen a una marca especifica

#contar_por_categoria(lista, categoria)
#Cuenta cuántos productos hay dentro de una categora determinada