# Lista de empleados
empleados = [
    {'id': 101, 'nombre': 'Ana', 'apellido': 'García', 'departamento': 'Ventas', 'salario': 35000, 'activo': True},
    {'id': 102, 'nombre': 'Carlos', 'apellido': 'López', 'departamento': 'Técnico', 'salario': 42000, 'activo': True},
    {'id': 103, 'nombre': 'María', 'apellido': 'Rodríguez', 'departamento': 'Ventas', 'salario': 38000, 'activo': False},
    {'id': 104, 'nombre': 'José', 'apellido': 'Martínez', 'departamento': 'Inventario', 'salario': 30000, 'activo': True}
]


#Buscar empleado por nombre completo
def buscar_por_nombre_completo(lista, nombre, apellido):
    for empleado in lista:
        if empleado['nombre'].lower() == nombre.lower() and empleado['apellido'].lower() == apellido.lower():
            return empleado
    return None

#Buscar empleados por departamento
def buscar_por_departamento(lista, departamento):
    resultado = []
    for empleado in lista:
        if empleado['departamento'].lower() == departamento.lower():
            resultado.append(empleado)
    return resultado

#Buscar empleados activos
def buscar_empleados_activos(lista):
    resultado = []
    for empleado in lista:
        if empleado['activo']:
            resultado.append(empleado)
    return resultado

#Pruebas
print(" Buscar por nombre completo:")
print(buscar_por_nombre_completo(empleados, "María", "Rodríguez"))

print("\n Buscar por departamento:")
print(buscar_por_departamento(empleados, "Ventas"))

print("\n Buscar empleados activos:")
print(buscar_empleados_activos(empleados))


#readme

#Este programa usa busqueda lineal para encontrar empleados dentro de una lista
#Cada empleado tiene datos como nombre departamento salario y si est activo o no

#buscar_por_nombre_completo(lista, nombre, apellido)
#Recorre toda la lista y compara el nombre y apelli
#Devuelve el empleado si coincide o None si no lo encuentra

#buscar_por_departamento(lista departamento)
#Devuelve todos los empleados que trabajan en el mismo departamento

#buscar_empleados_activos(lista)
#Devuelve solo los empleados que están activos (True)