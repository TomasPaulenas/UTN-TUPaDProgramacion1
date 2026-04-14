#ejercicio 1
print("=== Ejercicio 1 ===")

nombre = input("Ingrese el nombre del cliente: ")
while nombre == "" or nombre.isalpha() == False:
    print("Error")
    nombre = input("Ingrese el nombre del cliente: ")

cantidad = input("Ingrese cantidad de productos: ")
while cantidad.isdigit() == False or int(cantidad) <= 0:
    print("Error")
    cantidad = input("Ingrese cantidad de productos: ")

cantidad = int(cantidad)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(cantidad):
    precio = input("Ingrese precio del producto: ")
    while precio.isdigit() == False:
        print("Error")
        precio = input("Ingrese precio del producto: ")

    precio = int(precio)
    total_sin_descuento = total_sin_descuento + precio

    descuento = input("¿Tiene descuento? S/N: ")
    while descuento.lower() != "s" and descuento.lower() != "n":
        print("Error")
        descuento = input("¿Tiene descuento? S/N: ")

    if descuento.lower() == "s":
        total_con_descuento = total_con_descuento + (precio - precio * 0.10)
    else:
        total_con_descuento = total_con_descuento + precio

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print("Total sin descuentos: $", total_sin_descuento)
print("Total con descuentos: $", total_con_descuento)
print("Ahorro total: $", ahorro)
print(f"Promedio por producto: ${promedio:.2f}")


#ejercicio 2

print("=== Ejercicio 2 ===")

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3 and acceso == False:
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido")
    else:
        print("Error: credenciales inválidas")
        intentos = intentos + 1

if acceso == False:
    print("Cuenta bloqueada")
else:
    opcion = 0

    while opcion != 4:
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mostrar mensaje")
        print("4. Salir")

        opcion = input("Opción: ")
        while opcion.isdigit() == False:
            print("Error: ingrese un número válido")
            opcion = input("Opción: ")

        opcion = int(opcion)

        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango")
        elif opcion == 1:
            print("Inscripto")
        elif opcion == 2:
            nueva = input("Nueva clave: ")
            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres")
            else:
                confirmar = input("Confirmar nueva clave: ")
                if nueva == confirmar:
                    clave_correcta = nueva
                    print("Clave cambiada")
                else:
                    print("Error: las claves no coinciden")
        elif opcion == 3:
            print("Seguí adelante, vas bien")
        elif opcion == 4:
            print("Saliendo...")



#ejercicio 3

print("=== Ejercicio 3 ===")

operador = input("Ingrese nombre del operador: ")
while operador == "" or operador.isalpha() == False:
    print("Error")
    operador = input("Ingrese nombre del operador: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = 0

while opcion != 5:
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opción: ")
    while opcion.isdigit() == False:
        print("Error")
        opcion = input("Opción: ")

    opcion = int(opcion)

    if opcion == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            print("Error")
            dia = input("Día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente: ")
        while paciente == "" or paciente.isalpha() == False:
            print("Error")
            paciente = input("Nombre del paciente: ")

        if dia == "1":
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Paciente repetido")
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno reservado")
            elif lunes2 == "":
                lunes2 = paciente
                print("Turno reservado")
            elif lunes3 == "":
                lunes3 = paciente
                print("Turno reservado")
            elif lunes4 == "":
                lunes4 = paciente
                print("Turno reservado")
            else:
                print("No hay lugar")
        else:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Paciente repetido")
            elif martes1 == "":
                martes1 = paciente
                print("Turno reservado")
            elif martes2 == "":
                martes2 = paciente
                print("Turno reservado")
            elif martes3 == "":
                martes3 = paciente
                print("Turno reservado")
            else:
                print("No hay lugar")

    elif opcion == 2:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            print("Error")
            dia = input("Día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente: ")
        while paciente == "" or paciente.isalpha() == False:
            print("Error")
            paciente = input("Nombre del paciente: ")

        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                print("Turno cancelado")
            elif lunes2 == paciente:
                lunes2 = ""
                print("Turno cancelado")
            elif lunes3 == paciente:
                lunes3 = ""
                print("Turno cancelado")
            elif lunes4 == paciente:
                lunes4 = ""
                print("Turno cancelado")
            else:
                print("Paciente no encontrado")
        else:
            if martes1 == paciente:
                martes1 = ""
                print("Turno cancelado")
            elif martes2 == paciente:
                martes2 = ""
                print("Turno cancelado")
            elif martes3 == paciente:
                martes3 = ""
                print("Turno cancelado")
            else:
                print("Paciente no encontrado")

    elif opcion == 3:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            print("Error")
            dia = input("Día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes2 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes3 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes4 != "":
            ocupados_lunes = ocupados_lunes + 1

        if martes1 != "":
            ocupados_martes = ocupados_martes + 1
        if martes2 != "":
            ocupados_martes = ocupados_martes + 1
        if martes3 != "":
            ocupados_martes = ocupados_martes + 1

        print("Lunes ocupados:", ocupados_lunes)
        print("Lunes libres:", 4 - ocupados_lunes)
        print("Martes ocupados:", ocupados_martes)
        print("Martes libres:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate")

    elif opcion == 5:
        print("Sistema cerrado")
    else:
        print("Opción inválida")

#ejercicio 4

print("=== Ejercicio 4 ===")

agente = input("Ingrese nombre del agente: ")
while agente == "" or agente.isalpha() == False:
    print("Error")
    agente = input("Ingrese nombre del agente: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
seguidas_forzar = 0
bloqueado = False

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueado == False:
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma)

    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Opción: ")
    while opcion.isdigit() == False or (opcion != "1" and opcion != "2" and opcion != "3"):
        print("Error")
        opcion = input("Opción: ")

    if opcion == "1":
        seguidas_forzar = seguidas_forzar + 1
        energia = energia - 20
        tiempo = tiempo - 2

        if seguidas_forzar == 3:
            alarma = True
            print("La cerradura se trabó y se activó la alarma")
        else:
            if energia < 40:
                numero = input("Ingrese un número del 1 al 3: ")
                while numero.isdigit() == False or (numero != "1" and numero != "2" and numero != "3"):
                    print("Error")
                    numero = input("Ingrese un número del 1 al 3: ")

                if numero == "3":
                    alarma = True
                    print("Se activó la alarma")

            if alarma == False:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Abriste una cerradura")

    elif opcion == "2":
        seguidas_forzar = 0
        energia = energia - 10
        tiempo = tiempo - 3

        for i in range(4):
            codigo_parcial = codigo_parcial + "A"
            print("Código:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas = cerraduras_abiertas + 1
            print("Se abrió una cerradura")

    elif opcion == "3":
        seguidas_forzar = 0
        energia = energia + 15
        if energia > 100:
            energia = 100
        tiempo = tiempo - 1

        if alarma == True:
            energia = energia - 10

        print("Descansaste")

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueado = True

if cerraduras_abiertas == 3:
    print("VICTORIA")
elif bloqueado == True:
    print("DERROTA: sistema bloqueado")
else:
    print("DERROTA")


#ejercicio 5

print("=== Ejercicio 5 ===")

nombre = input("Nombre del Gladiador: ")
while nombre == "" or nombre.isalpha() == False:
    print("Error: Solo se permiten letras")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_base = 15
danio_enemigo = 12
juego = True

while vida_jugador > 0 and vida_enemigo > 0:
    print(nombre, "HP:", vida_jugador, "| Enemigo HP:", vida_enemigo, "| Pociones:", pociones)
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ")
    while opcion.isdigit() == False or (opcion != "1" and opcion != "2" and opcion != "3"):
        print("Error: Ingrese un número válido")
        opcion = input("Opción: ")

    if opcion == "1":
        if vida_enemigo < 20:
            danio = danio_base * 1.5
        else:
            danio = danio_base

        vida_enemigo = vida_enemigo - danio
        print("Atacaste al enemigo por", danio, "puntos de daño")

    elif opcion == "2":
        for i in range(3):
            vida_enemigo = vida_enemigo - 5
            print("Golpe conectado por 5 de daño")

    elif opcion == "3":
        if pociones > 0:
            vida_jugador = vida_jugador + 30
            pociones = pociones - 1
            print("Te curaste 30 puntos")
        else:
            print("No quedan pociones")

    if vida_enemigo > 0:
        vida_jugador = vida_jugador - danio_enemigo
        print("El enemigo te atacó por 12 puntos de daño")

if vida_jugador > 0:
    print("VICTORIA,", nombre, "ha ganado la batalla")
else:
    print("DERROTA. Has caído en combate")

