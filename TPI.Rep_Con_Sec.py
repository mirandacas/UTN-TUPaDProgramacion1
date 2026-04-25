#Ejercicio 1: Caja de Kiosco:

"""nom_clien = input("Ingrese su nombre: ")
while not nom_clien.isalpha():
    nom_clien = input("Error: Ingrese su nombre (sólo con letras): ")

cantidad = input("Ingrese cantidad de productos a comprar: ")
while not cantidad.isdigit() or int(cantidad) == 0:
    cantidad = input("Error: Debe ingresar una cantidad positiva de productos: ")

cantidad = int(cantidad)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(cantidad):
    print(f"\nProducto {i+1}")

    precio = input("Ingrese precio del producto: ")
    while not precio.isdigit() or int(precio) == 0:
        precio = input("Error: Ingrese un número entero: ")

    precio = int(precio)

    descuento = input("¿El producto tiene descuento? (s/n): ").lower()
    while descuento != "s" and descuento != "n":
        descuento = input("Error: Ingrese 's' o 'n': ").lower()

    total_sin_descuento += precio

    if descuento == "s":
        precio_descuento = precio * 0.9
    else:
        precio_descuento = precio

    total_con_descuento += precio_descuento

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print("\n* RESULTADOS *")
print(f"Cliente: ", nom_clien)
print(f"Cantidad de productos: ", cantidad)
print(f"Total sin descuentos: ", total_sin_descuento)
print(f"Total con descuentos: ", total_con_descuento)
print(f"Ahorro total: ", ahorro)
print(f"Promedio por producto: {promedio:.2f}")


#Ejercicio 2: Acceso al Campus y Menú Seguro

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
max_intentos = 3

while intentos < max_intentos:
    print(f"\n Intento {intentos+1} de 3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido...")
        break
    else: 
        print("Error: Credenciales inválidas.")
        intentos += 1

if intentos == max_intentos:
    print("Cuenta bloqueada.")
else:
    while True:
        print("\n1.Estado")
        print("\n2.Cambiar clave")
        print("\n3.Mensaje super motivacional")
        print("\n4.Salir")

        opcion = input("\nOpción que desea: ")

        if not opcion.isdigit():
            print("Error: Ingrese un número válido.")
            continue

        opcion = int(opcion)

        if opcion <1 or opcion > 4:
            print("Error: Opción fuera de rango.")
            continue

        if opcion == 1:
            print("Estado: Inscripto.")
        elif opcion == 2:
            nueva_clave = input("Nueva clave: ")

            if len(nueva_clave) < 6:
                print("Error: La clave debe tener mínimo 6 caracteres.")
                continue

            confirmacion = input("Confirmar clave: ")

            if nueva_clave != confirmacion:
                print("Error: Las claves no coinciden.")
            else:
                print("Clave actualizada correctamente.")

        elif opcion == 3:
            print("Todavía podes meterte a psicología. Ánimo.")

        elif opcion == 4:
            print("Saliendo del menú...")
            break

#Ejercicio 3(ALTA): Agenda de turnos con nombres

#Lunes (4 turnos)
l1 = ""
l2 = ""
l3 = ""
l4 = ""

#Martes (3 turnos)
m1 = ""
m2 = ""
m3 = ""

while True:
    operador = input("Ingrese el nombre del operador: ")
    if operador.isalpha():
        break
    else: 
        print("Error: Ingrese sólo letras.")


while True:
    print("\n1.Reservar turno")
    print("2.Cancelar turno")
    print("3.Ver agenda del día")
    print("4.Ver resumen general")
    print("5.Cerrar sistema")

    opcion = input("Ingrese una opción: ")

    if not opcion.isdigit():
        print("Error: Ingrese un número válido.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 5:
        print("Error: Opción fuera de rango.")
        continue

    if opcion == 1:
        dia = input("Día a reservar (1= Luneas, 2= Martes)")

        if dia not in ["1", "2"]:
            print("Error: día inválido.")
            continue

        nombre = input("Nombre del paciente: ").isalpha()

        if dia == "1":
            if nombre in (l1,l2,l3,l4):
                print("Nombre repetido.")
            elif l1 == "":
                l1 = nombre
            elif l2 == "":
                l2 = nombre
            elif l3 == "":
                l3 = nombre
            elif l4 == "":
                l4 = nombre
            else:
                print("No hay turnos disponibles.")

        else:
            if nombre in (m1, m2, m3):
                print("Nombre repetido.")
            elif m1 == "":
                m1 = nombre
            elif m2 == "":
                m2 = nombre
            elif m3 == "":
                m3 = nombre
            else:
                print("No hay turnos disponibles.")

    elif opcion == 2:
        dia = input("Elija el día del turno reservado para cancelar (1= Luneas, 2= Martes): ")

        if dia not in ["1", "2"]:
            print("Error: día inválido.")
            continue

        nombre = input("Nombre del paciente: ").isalpha()

        if dia == "1":
            if l1 == nombre:
                l1 = ""
            elif l2 == nombre:
                l2 = ""
            elif l3 == nombre:
                l3 = ""
            elif l4 == nombre:
                l4 = ""
            else:
                print("No se encontró el turno.")
        else:
            if m1 == nombre:
                m1 = ""
            elif m2 == nombre:
                m2 = ""
            elif m3 == nombre:
                m3 = ""
            else:
                print("No se encontró el turno.")

    elif opcion == 3:
        dia = input("Ver agenda de la semana (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("\nLunes:")
            print("Turno 1:", l1 if l1 != "" else "Libre")
            print("Turno 2:", l2 if l2 != "" else "Libre")
            print("Turno 3:", l3 if l3 != "" else "Libre")
            print("Turno 4:", l4 if l4 != "" else "Libre")
        elif dia == "2":
            print("\nMartes:")
            print("Turno 1:", m1 if m1 != "" else "Libre")
            print("Turno 2:", m2 if m2 != "" else "Libre")
            print("Turno 3:", m3 if m3 != "" else "Libre")
        else:
            print("Error: día inválido.")

    elif opcion == 4:
        ocupados_lunes = 0
        if l1 != "": ocupados_lunes += 1
        if l2 != "": ocupados_lunes += 1
        if l3 != "": ocupados_lunes += 1
        if l4 != "": ocupados_lunes += 1

        ocupados_martes = 0
        if m1 != "": ocupados_martes += 1
        if m2 != "": ocupados_martes += 1
        if m3 != "": ocupados_martes += 1  

        print("\nResumen:")
        print("Lunes - Ocupados:", ocupados_lunes, "Disponibles:", 4 - ocupados_lunes)
        print("Martes - Ocupados:", ocupados_martes, "Disponibles:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes.")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes.")
        else:
            print("Empate.")      

    elif opcion == 5:
        print("Cerrando sistema...")
        break

#Ejercicio 4: Escape Room: La Bóveda

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

agente = input("Ingrese el nombre del agente: ")
while not agente.isalpha():
    agente = input("Nombre inválido, sólo debe contener letras: ")

forzar_conteo = 0

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
    print("\n... ESTADO ...")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
  
    if alarma == False:
        print("Alarma: Desactivada.")
    else:
        print("Alarma: Activada.")

    print("\n... MENÚ DE ACCIONES ...")
    print("1. Forzar cerradura (costo: -20 energía, -2 timepo)")
    print("2. Hackear panel (costo: -10 energía, -3 tiempo)")
    print("3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma Activada: -10 energía extra)")

    opcion = input("Elija una opción: ")
    while not opcion.isdigit():
        opcion = input("Opción inválida. INgrese un número: ")

    opcion = int(opcion)

#forzar
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        forzar_conteo += 1

        if energia < 40:
            confirmar = input("Riesgo de alarma, ¿desea continuar? (1= No, 2= Si): ")
            while not confirmar.isdigit():
                confirmar = input("Ingrese 1 o 2: ")
            if confirmar == "2":
                alarma = True

        if forzar_conteo == 3:
            alarma = True
            print("La cerradura se trabó. Alarma activada.")
        else:
            if alarma == False:
                cerraduras_abiertas += 1
                print("Cerraduras abiertas.")

#hackeo
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        forzar_conteo = 0

        for i in range(4):
            codigo_parcial += "A"
            print("Hackeo en proceso...", codigo_parcial)

            if len(codigo_parcial) >= 8:
                cerraduras_abiertas += 1
                print("Se abrió una cerradura automáticamente.")

#descansito
    elif opcion == 3:
        tiempo -= 1
        forzar_conteo = 0

        if alarma == True:
            energia += 5
        else:
            energia += 15

        if energia > 100:
            energia = 100

    else:
        print("Opción inválida, elija un número del 1 al 3.")

#bloqueo alarma

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado por alarma. Ha perdido.")
        break

print("\n... RESULTADO FINAL ...")
if cerraduras_abiertas == 3:
    print("¡VICTORIA!")
elif energia <= 0 or tiempo <= 0:
    print("¡DERROTA!")
else:
    alarma == True
    print("¡DERROTA! Bóveda bloqueada por alarma.")"""

#Ejercicio 5: Escape Room: La Arena del Gladiador

gladiador = input("Ingrese el nombre de su Gladiador: ")
while not gladiador.isalpha():
    gladiador = input("Error: Su nombre solo puede contener letras: ")

vida_gladiador = 100
vida_enemigo = 100
pociones = 3
daño_ataquepesado = 15
dañoenemigo = 12
turno_gladiador = True

print("\n... INICIO DEL COMBATE ...")

while vida_enemigo > 0 and vida_gladiador > 0:
    print(f"\n{gladiador} (HP: {vida_gladiador}) VS Enemigo (HP: {vida_enemigo}) - Cantidad de pociones: {pociones}")

    print("\n... TURNO DEL GLADIADOR ...")
    if turno_gladiador:
        print("\n... MENÚ DE ACCIONES...")
        print("1. ATAQUE PESADO")
        print("2. RÁFAGA VELOZ")
        print("3. CURAR")

        opcion = input("Elija una opción: ")
        while not opcion.isdigit() or opcion < "1" and opcion > "3":
            opcion = input("Error: Opción inválida, vuelva a intentarlo: ")

        if opcion == "1":
            print("¡Has elegido ATAQUE PESADO!")
            danioo = daño_ataquepesado

            if vida_enemigo < 20:
                danio = danioo * 1.5

            vida_enemigo = vida_enemigo - danioo
            print("¡Atacaste al enemigo por {danio} de daño!")

        elif opcion == "2":
            print("¡Has elegido RÁFAGA VELOZ¡")
            for i in range(3):
                vida_enemigo = vida_enemigo - 5
                print("¡Golpe conectado por 5 de daño!")

        elif opcion == "3":
            print("¡Has elegido: CURAR¡")
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1
                print("¡Usaste una poción para curarte! +30 HP.")
            else:
                print("¡No te quedan más pociones¡")
        
        turno_gladiador = False

        print("\n... TURNO DEL ENEMIGO ...")
    else:
        vida_gladiador = vida_gladiador - dañoenemigo    
        print("¡El enemigo te atacó por 12 puntos de daño¡")

        print("\n... TURNO DEL GLADIADOR ...")
        turno_gladiador = True

print("\n... FIN DEL JUEGO ...")
if vida_gladiador <= 0: 
    print("¡DERRORA!: " + gladiador + " ha caído en conbate.")
else:
    print("¡VICTORIA!: " + gladiador + " ha ganado la batalla.")
            
