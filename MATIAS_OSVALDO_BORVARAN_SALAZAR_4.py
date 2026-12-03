def validarApodo(ApodoIngresado):

    return ApodoIngresado.strip() != ""



def validarMeses(MesesIngresados):

    return MesesIngresados >= 2



def validarTemperatura(TemperaturaIngresada):

    return TemperaturaIngresada > 30.0



def mostrarMenu():

    print("\n========== MENÚ PRINCIPAL ==========")

    print("1. Registrar mascota")

    print("2. Consultar mascota")

    print("3. Dar de baja mascota")

    print("4. Actualizar estado")

    print("5. Listar mascotas")

    print("6. Salir")

    print("=====================================")



def LeerOpcionMenu():

    opcionValida = False

    opcionElegida = 0


    while not opcionValida:

        opcionTexto = input("Elija una opción: ")

        try:

            opcionElegida = int(opcionTexto)

        except ValueError:

            print(f"Error: '{opcionTexto}' no se puede ingresar como opción. Escriba un número del 1 al 6.")

            continue


        if opcionElegida < 1 or opcionElegida > 6:

            print(f"Error: la opción {opcionElegida} no existe. Escriba un número del 1 al 6.")

        else:

            opcionValida = True


    return opcionElegida



def LeerApodo(preguntaUsuario):

    ApodoValido = False

    ApodoIngresado = ""


    while not ApodoValido:

        ApodoIngresado = input(preguntaUsuario)

        if validarApodo(ApodoIngresado):

            ApodoValido = True

        else:

            print("Error: el Apodo no se puede dejar vacío ni escribir solo espacios.")


    return ApodoIngresado.strip()



def LeerMeses():

    MesesValidos = False

    MesesIngresados = 0


    while not MesesValidos:

        MesesTexto = input("Meses de la mascota: ")

        try:

            MesesIngresados = int(MesesTexto)

        except ValueError:

            print(f"Error: '{MesesTexto}' no se puede ingresar como Meses. Debe ser un número entero (sin letras ni decimales).")

            continue


        if validarMeses(MesesIngresados):

            MesesValidos = True

        else:

            print(f"Error: {MesesIngresados} Meses no se puede ingresar. Debe ser un número entero mayor o igual a 2.")


    return MesesIngresados



def LeerTemperatura():

    TemperaturaValida = False

    TemperaturaIngresada = 0.0


    while not TemperaturaValida:

        TemperaturaTexto = input("Temperatura de la mascota (°C): ")

        try:

            TemperaturaIngresada = float(TemperaturaTexto)

        except ValueError:

            print(f"Error: '{TemperaturaTexto}' no se puede ingresar como Temperatura. Debe ser un número (por ejemplo 38.5).")

            continue


        if validarTemperatura(TemperaturaIngresada):

            TemperaturaValida = True

        else:

            print(f"Error: la Temperatura '{TemperaturaTexto}' no se puede ingresar. Debe ser un número mayor que 30.0.")


    return TemperaturaIngresada



def registrar_mascota(ListaMascotas):

    ApodoIngresado = LeerApodo("Apodo de la mascota: ")

    MesesIngresados = LeerMeses()

    TemperaturaIngresada = LeerTemperatura()


    mascotaNueva = {

        "Apodo": ApodoIngresado,

        "Meses": MesesIngresados,

        "Temperatura": TemperaturaIngresada,

        "vacunado": False,

    }

    ListaMascotas.append(mascotaNueva)

    print(f"Mascota '{ApodoIngresado}' registrada correctamente.")



def buscarMascota(ListaMascotas, ApodoBuscado):

    for posicionActual in range(len(ListaMascotas)):

        if ListaMascotas[posicionActual]["Apodo"] == ApodoBuscado:

            return posicionActual

    return -1



def actualizarEstado(ListaMascotas):

    for mascotaActual in ListaMascotas:

        if mascotaActual["Temperatura"] <= 38.5:

            mascotaActual["vacunado"] = True

        else:

            mascotaActual["vacunado"] = False



def ListarMascotas(ListaMascotas):

    actualizarEstado(ListaMascotas)


    print("\n=== REGISTRO DE MASCOTAS ===")

    if len(ListaMascotas) == 0:

        print("No hay mascotas registradas.")


    for mascotaActual in ListaMascotas:

        if mascotaActual["vacunado"]:

            estadoTexto = "VACUNADO"

        else:

            estadoTexto = "PENDIENTE VACUNA"


        print(f"\nApodo: {mascotaActual['Apodo']}")

        print(f"Meses: {mascotaActual['Meses']}")

        print(f"Temperatura: {mascotaActual['Temperatura']}")

        print(f"Estado: {estadoTexto}")


def main():

    ListaMascotas = []

    opcionElegida = 0


    while opcionElegida != 6:

        mostrarMenu()

        opcionElegida = LeerOpcionMenu()


        if opcionElegida == 1:

            registrar_mascota(ListaMascotas)


        elif opcionElegida == 2:

            ApodoBuscado = LeerApodo("Apodo de la mascota a consultar: ")

            posicionEncontrada = buscarMascota(ListaMascotas, ApodoBuscado)

            if posicionEncontrada != -1:

                mascotaEncontrada = ListaMascotas[posicionEncontrada]

                if mascotaEncontrada["vacunado"]:

                    estadoTexto = "VACUNADO"

                else:

                    estadoTexto = "PENDIENTE VACUNA"

                print(f"Mascota encontrada en la posición {posicionEncontrada}:")

                print(f"Apodo: {mascotaEncontrada['Apodo']}")

                print(f"Meses: {mascotaEncontrada['Meses']}")

                print(f"Temperatura: {mascotaEncontrada['Temperatura']}")

                print(f"Estado: {estadoTexto}")

            else:

                print(f"La mascota con Apodo '{ApodoBuscado}' no se encuentra registrada.")


        elif opcionElegida == 3:

            ApodoEliminar = LeerApodo("Apodo de la mascota a dar de baja: ")

            posicionEncontrada = buscarMascota(ListaMascotas, ApodoEliminar)

            if posicionEncontrada != -1:

                mascotaEliminar = ListaMascotas[posicionEncontrada]

                ListaMascotas.remove(mascotaEliminar)

                print(f"La mascota '{ApodoEliminar}' fue dada de baja.")

            else:

                print(f"La mascota con Apodo '{ApodoEliminar}' no se encuentra registrada.")


        elif opcionElegida == 4:

            actualizarEstado(ListaMascotas)

            print("Estado de todas las mascotas actualizado.")


        elif opcionElegida == 5:

            ListarMascotas(ListaMascotas)


        elif opcionElegida == 6:

            print("Gracias por utilizar el sistema veterinario. ¡Hasta pronto!")

main()