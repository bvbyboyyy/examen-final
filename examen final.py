#========
#DICCIONARIOS
#========recorridos = {
recorridos = { 
'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'día', True],
'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'día', False],
'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'día', True],
'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
'R006': ['Santiago', 'Rancagua', 90, 'normal', 'día', True],
}
venta = {
'R001': [7990, 20],
'R002': [25990, 0],
'R003': [1990, 35],
'R004': [12990, 8],
'R005': [18990, 3],
'R006': [4990, 12],
}
def leer_opcion():
    while True :
        try:
            opcion = int(input("ingrese opcion"))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("debe seleccionar una opcion valida")

        except ValueError:
            print("debe seleccionar una opcion valida")

#validaciones
def validar_codigo(codigo, recorrido):
    codigo = codigo.strip().upper()
    if codigo == "":
        return False
    if codigo in recorridos:
        return False
    return True
def validar_origen(origen):
    if origen.strip() == "":
        return False
    return True
def validar_distancia(distancia):
    if distancia > 0:
        return True
    return False
def validar_tipo_bus(tipo_bus):
    tipo_bus = tipo_bus.lower()
    if tipo_bus == "normal":
        return True
    if tipo_bus == "semi-cama":
        return True
    if tipo_bus == "cama":
        return True
    return False
def validar_servicio(servicio):
    servicio = servicio.lower()
    if servicio == "dia":
        return True
    if servicio == "noche":
        return True
    return False
def validar_wifi(wifi):
    wifi = wifi.lower()
    if wifi == "s":
        return True
    if wifi == "n":
        return True
    return False
def validar_asientos(asientos):
    if asientos >= 0:
        return True
    return False

# opcion 1
def asientos_origen(origen, recorridos, ventas):
    total = 0
    for codigo in recorridos :
        if recorridos[codigo][0].lower() == origen.lower():
            total += ventas[codigo][1]
    print("el total de asientos disponibles es:", total)

#opcion 2
def busqueda_precio(p_min, p_max, recorridos, venta):
    lista = []
    for codigo in venta :
        precio = venta[codigo][0]
        asientos = venta[codigo][1]
        if precio >= p_min and precio<= p_max and asientos != 0:
            origen = recorridos[codigo][0]
            destino = recorridos[codigo][1]

            lista.append(f"{origen}-{destino}--{codigo}")
            lista.sort()
            if len(lista) == 0:
                print("no hay recorridos en es rango de precios")
            else:
                print("los recorridos encontrados son:")
                print(lista)

def buscar_codigo(codigo, venta):
    codigo = codigo.upper()
    for cod in venta:
        if cod.upper() == codigo:
            return True
        return False
    
def actualizar_precio(codigo, nuevo_precio, venta):
    codigo = codigo.upper()
    if buscar_codigo(codigo, venta):
        venta[codigo][0] = nuevo_precio
        return True
    return False

def eliminar_recorrido(codigo, recorridos, venta):
    codigo = codigo.upper()
    if buscar_codigo(codigo, venta):
        del recorridos[codigo]
        del venta[codigo]
        return True
    return False


def agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, tiene_wifi, precio, asientos, recorridos, venta):
    codigo = codigo.upper()
    if codigo in recorridos:
        return False
    recorridos[codigo] = [ 
        origen,
        destino,
        distancia,
        tipo_bus,
        servicio,
        tiene_wifi,
 ]
    venta[codigo] = [ 
        precio,
        asientos,
 ]

    return True
elif opcion == 4:
    codigo = input("Ingrese código del recorrido: ").strip().upper()
    origen = input("Ingrese origen: ").strip()
    destino = input("Ingrese destino: ").strip()
    distancia = int(input("Ingrese distancia (km): "))
    tipo_bus = input("Ingrese tipo de bus (normal/semi-cama/cama): ").lower()
    servicio = input("Ingrese servicio (dia/noche): ").lower()
    wifi = input("¿Tiene WiFi? (s/n): ").lower()
    precio = int(input("Ingrese precio: "))
    asientos = int(input("Ingrese asientos: "))
    tiene_wifi = True if wifi == "s" else False
    if not validar_codigo(codigo, recorridos):
        print("Código inválido o ya existe")
    elif not validar_origen(origen):
        print("Origen inválido")
    elif not validar_destino(destino):
        print("Destino inválido")
    elif not validar_distancia(distancia):
        print("Distancia inválida")
    elif not validar_tipo_bus(tipo_bus):
        print("Tipo de bus inválido")
    elif not validar_servicio(servicio):
        print("Servicio inválido")
    elif not validar_wifi(wifi):
        print("WiFi inválido")
    elif not validar_precio(precio):
        print("Precio inválido")
    elif not validar_asientos(asientos):
        print("Cantidad de asientos inválida")
    else:
        if agregar_recorrido(
        codigo,
        origen,
        destino,
        distancia,
        tipo_bus,
        servicio,
        tiene_wifi,
        precio,
        asientos,
        recorridos,
        venta
    ):  
           print("recorrido agregado")
        else:
           print("el codigo ya existe")

# 
while True :
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Asientos por ciudad de origen")
    print("2. Búsqueda de recorridos por rango de precio")
    print("3. Actualizar precio de recorrido")
    print("4. Agregar recorrido")
    print("5. Eliminar recorrido")
    print("6. Salir")
    print("=====================================")
    opcion = leer_opcion()
    if opcion == 1:
        origen = input("Ingrese ciudad de origen a consultar: ")
        asientos_origen(origen, recorridos, venta)
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                print("Debe ingresar un rango válido")
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(p_min, p_max, recorridos, venta)
    elif opcion == 3:
        while True:
            codigo = input("Ingrese código del recorrido: ").upper()
            nuevo_precio = int(input("Ingrese nuevo precio: "))
            if actualizar_precio(codigo, nuevo_precio, venta):
                print("Precio actualizado")
            else:
                print("El código no existe")
            seguir = input("¿Desea actualizar otro precio (s/n)?: ").lower()
            if seguir == "n":
                break
    elif opcion == 4:
        pass
    elif opcion == 5:
        codigo = input("Ingrese código del recorrido: ").upper()
        if eliminar_recorrido(codigo, recorridos, venta):
            print("Recorrido eliminado")
        else:
            print("El código no existe")
    elif opcion == 6:
        print("Programa finalizado.")
        break
pass



    