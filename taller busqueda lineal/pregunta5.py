# Lista de productos
productos = [
    {'id': 1, 'nombre': 'iPhone 15', 'marca': 'Apple', 'categoria': 'Smartphone', 'precio': 999.99, 'stock': 10},
    {'id': 2, 'nombre': 'Samsung Galaxy S24', 'marca': 'Samsung', 'categoria': 'Smartphone', 'precio': 899.99, 'stock': 8},
    {'id': 3, 'nombre': 'MacBook Air M3', 'marca': 'Apple', 'categoria': 'Laptop', 'precio': 1299.99, 'stock': 5},
    {'id': 4, 'nombre': 'Dell XPS 13', 'marca': 'Dell', 'categoria': 'Laptop', 'precio': 1199.99, 'stock': 0},
    {'id': 5, 'nombre': 'Sony WH-1000XM5', 'marca': 'Sony', 'categoria': 'Audífonos', 'precio': 399.99, 'stock': 15}
]


#Buscar productos disponibles
def buscar_disponibles():
    for p in productos:
        if p['stock'] > 0:
            print(p)

#Buscar por marca
def buscar_por_marca():
    marca = input("Ingrese la marca: ")
    for p in productos:
        if p['marca'].lower() == marca.lower():
            print(p)

#Buscar por rango de precios
def buscar_por_rango():
    minimo = float(input("Ingrese precio mínimo: "))
    maximo = float(input("Ingrese precio máximo: "))
    for p in productos:
        if minimo <= p['precio'] <= maximo:
            print(p)

#Contar productos por categoría
def contar_por_categoria():
    categoria = input("Ingrese la categoría: ")
    contador = 0
    for p in productos:
        if p['categoria'].lower() == categoria.lower():
            contador += 1
    print("Hay", contador, "productos en la categoría", categoria)


#Menu principal
while True:
    print("\n===== MENÚ DE BÚSQUEDA =====")
    print("1. Ver productos disponibles")
    print("2. Buscar productos por marca")
    print("3. Buscar por rango de precios")
    print("4. Contar productos por categoría")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        buscar_disponibles()
    elif opcion == "2":
        buscar_por_marca()
    elif opcion == "3":
        buscar_por_rango()
    elif opcion == "4":
        contar_por_categoria()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida, intente de nuevo.")


#readme 

#Este programa usa un menu para hacer diferentes busquedas con los productos

#Muestra un menu con opciones
#El usuario elige lo que quiere buscar (por ejemplo, ver productos disponibles o buscar por marca)
#El programa recorre la lista y muestra los resultados
#Si elige “Salir” el programa termina

#Opciones del menú
#Ver productos disponibles (stock > 0)
#Buscar por marca
#Buscar productos dentro de un rango de precios
#Contar cuántos productos hay en una categoría
#Salir del programa
