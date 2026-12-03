
total = 0
maximo_ingreso = 0
maxima_unidad = ""
cantidad_unidad = ""
diccionario_opciones = {}
cantidad_vendida = 0

ventas = [
    {"producto": "Laptop", "cantidad": 2, "precio": 15000},
    {"producto": "Mouse", "cantidad": 5, "precio": 250},
    {"producto": "Teclado", "cantidad": 3, "precio": 700},
    {"producto": "Monitor", "cantidad": 2, "precio": 4500},
    {"producto": "Laptop", "cantidad": 1, "precio": 15000},
    {"producto": "Mouse", "cantidad": 8, "precio": 250},
    {"producto": "Monitor", "cantidad": 1, "precio": 4500},
]

def directorio_opciones(ventas,diccionario_opciones,total):

    for i in ventas:

        precio_unitario = i["precio"]
        producto = i["producto"]
        cantidad = int(i["cantidad"])

        subtotal = precio_unitario * cantidad
        total = total + subtotal

        if producto in diccionario_opciones:
            diccionario_opciones[producto]["ingreso"] += subtotal  # Modifico las variables creadas dentro del diccionario, precio y cantidad
            diccionario_opciones[producto]["cantidad"] += cantidad
            diccionario_opciones[producto]["precio unitario"] = precio_unitario
        else:
            diccionario_opciones.update({producto: {"producto": producto, "precio unitario": precio_unitario,
                                                    "cantidad": cantidad, "ingreso": subtotal}})  # Construyo un diccionario con más variables dentro

    return diccionario_opciones,total

def maximos(diccionario_opciones, maximo_ingreso, cantidad_vendida):
    for i in diccionario_opciones:
        variable = diccionario_opciones[i]["ingreso"]
        if variable >= maximo_ingreso:
            maximo_ingreso = variable
            maxima_unidad = diccionario_opciones[i]

    for i in diccionario_opciones:
        variable = diccionario_opciones[i]["cantidad"]
        if variable >= cantidad_vendida:
            cantidad_vendida = variable
            cantidad_unidad = diccionario_opciones[i]

    return diccionario_opciones, maximo_ingreso, cantidad_vendida, maxima_unidad, cantidad_unidad

diccionario_opciones, total = directorio_opciones(ventas,diccionario_opciones,total)
diccionario_opciones, maximo_ingreso,cantidad_vendida,maxima_unidad,cantidad_unidad = maximos(diccionario_opciones,maximo_ingreso,cantidad_vendida)

print("---------------------------------")
print("       REPORTE DE INGRESOS       ")
print("---------------------------------")
print(f'El total de ingreso es: ${total}\n')
print(f'La unidad con más ingresos fue: {maxima_unidad["producto"]}')
print(f'Total vendido de la unidad: ${maximo_ingreso}\n')
print(f'La unidad más vendida fue: {cantidad_unidad["producto"]}')
print(f'Total vendido de la unidad: {cantidad_vendida}\n')
print("---         DESGLOSE         ---\n")
for producto in diccionario_opciones:
    print(f'{diccionario_opciones[producto]["producto"]} - {diccionario_opciones[producto]["precio unitario"]}'
          f' - {diccionario_opciones[producto]["cantidad"]} - {diccionario_opciones[producto]["ingreso"]}')
