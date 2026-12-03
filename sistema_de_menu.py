#sistema multifuncional

#cotizador de productos

def cotizador():

    print("\n--- cotizador de productos ---")

    nombre1 = input("producto 1: ")
    precio1 = float(input("precio 1: $"))
    cantidad1 = int(input("cantidad 1: "))

    nombre2 = input("producto 2: ")
    precio2 = float(input("precio 2: $"))
    cantidad2 = int(input("cantidad 2: "))

    nombre3 = input("producto 3: ")
    precio3 = float(input("precio 3: $"))
    cantidad3 = int(input("cantidad 3: "))

    #calcular subtotales
    subtotal1 = precio1 * cantidad1
    subtotal2 = precio2 * cantidad2
    subtotal3 = precio3 * cantidad3

    subtotal = subtotal1 + subtotal2 + subtotal3
    iva = subtotal * 0.16
    total = subtotal + iva

    #resultados
    print("\n--- resultado de compra ---")
    print(nombre1, "subtotal: $", format(subtotal1, ".2f"))
    print(nombre2, "subtotal: $", format(subtotal2, ".2f"))
    print(nombre3, "subtotal: $", format(subtotal3, ".2f"))

    print("subtotal general: $", format(subtotal, ".2f"))
    print("iva: $", format(iva, ".2f"))
    print("total: $", format(total, ".2f"))


#tarifas museo

def tarifas_museo():

    print("\n--- tarifas de museo ---")

    edad = int(input("ingresa tu edad: "))
    estudiante = input("¿eres estudiante? (si/no): ").lower()

    if edad < 0:
        print("error: edad no valida")

    elif estudiante != "si" and estudiante != "no":
        print("error: respuesta no valida")

    else:

        if edad < 12:
            precio = 40

        elif edad < 60:
            precio = 100

        else:
            precio = 60

        #descuento
        descuento = 0

        if edad >= 12 and edad < 60 and estudiante == "si":
            descuento = precio * 0.25

        total = precio - descuento

        print("\nprecio original: $", format(precio, ".2f"))
        print("descuento: $", format(descuento, ".2f"))
        print("total a pagar: $", format(total, ".2f"))


#registro de ventas

def registro_ventas():

    print("\n--- registro de ventas ---")

    total = 0
    cantidad = 0
    venta_grande = False

    precio = float(input("precio de la venta (0 para salir): $"))

    while precio != 0:

        if precio < 0:
            print("cantidad incorrecta")

        else:
            total = total + precio
            cantidad = cantidad + 1

            if precio >= 1000:
                venta_grande = True

        precio = float(input("precio de la venta (0 para salir): $"))

    #calcular promedio
    if cantidad > 0:
        promedio = total / cantidad
    else:
        promedio = 0

    #resultados
    print("\n--- estadisticas ---")
    print("cantidad de ventas:", cantidad)
    print("total vendido: $", format(total, ".2f"))

    if cantidad > 0:
        print("promedio por venta: $", format(promedio, ".2f"))
    else:
        print("no existe un promedio calculable")

    print("venta de $1,000 o mas:")

    if venta_grande == True:
        print("si")
    else:
        print("no")


#consumo electrico

def calcular_consumo(anterior, actual):
    resultado = actual - anterior
    return resultado


def calcular_importe(consumo):
    total = consumo * 2.50 + 40
    return total


def mostrar_recibo(anterior, actual, consumo, importe):

    print("\n--- recibo de luz ---")
    print("lectura anterior:", anterior)
    print("lectura actual:", actual)
    print("consumo de luz:", consumo, "kWh")
    print("costo del consumo: $", format(consumo * 2.50, ".2f"))
    print("cuota fija: $40.00")
    print("total a pagar: $", format(importe, ".2f"))


def consumo_electrico():

    print("\n--- calculadora de consumo electrico ---")

    anterior = float(input("escribe la lectura anterior: "))
    actual = float(input("escribe la lectura actual: "))

    if anterior < 0 or actual < 0:
        print("error: no se permiten lecturas negativas")

    elif actual < anterior:
        print("la lectura actual no puede ser menor que la anterior")

    else:
        consumo = calcular_consumo(anterior, actual)
        importe = calcular_importe(consumo)

        mostrar_recibo(anterior, actual, consumo, importe)


#menu principal

def mostrar_menu():

    print("\n--- menu principal ---")
    print("1. cotizador de productos")
    print("2. tarifas de museo")
    print("3. registro de ventas")
    print("4. consumo electrico")
    print("0. salir")


#programa principal

opcion = -1

while opcion != "0":

    mostrar_menu()

    opcion = input("seleccione una opcion: ")

    if opcion == "1":
        cotizador()

    elif opcion == "2":
        tarifas_museo()

    elif opcion == "3":
        registro_ventas()

    elif opcion == "4":
        consumo_electrico()

    elif opcion == "0":
        print("gracias por utilizar el sistema")

    else:
        print("opcion no valida, intenta nuevamente")