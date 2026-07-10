def leer_opcion():
    while True:
        try:
            op = int(input("Ingrese una opcion: "))
            if 1 <= op <= 6:
                return op
            else:
                print("Debe seleccionar una opción valida")
        except ValueError:
            print("Debe seleccionar una opción valida")

def validar_codigo(codigo):
    if codigo.strip() != "":
        return False
    if buscar_codigo(codigo):
        return False
    return True

def validar_nombre_plan(nombre):
    return nombre.strip() != ""

def validar_tipo(tipo):
    return tipo.strip().lower() in ("mensual","trimestral","anual")

def validar_duracion_meses(duracion):
    try:
        valor = int(duracion)
        return valor > 0
    except ValueError:
        return False

def validar_acceso_piscina(acceso):
    return acceso.strip().lower() in ("s", "n")

def validar_incluye_clases(clases):
    return clases.strip().lower() in ("s", "n")

def validar_horario(horario):
    return horario.strip() != ""

def validar_precio(precio):
    try:
        valor = int(precio)
        return valor > 0
    except ValueError:
        return False

def validar_cupos(cupos):
    try:
        valor = int(cupos)
        return valor > 0
    except ValueError:
        return False



def cupos_tipo(tipo, planes, inscripciones):
    cupos_total = 0
    tipo_limpio = tipo.strip().lower()
    for k in planes.keys():
        if planes[k][1].strip().lower() == tipo_limpio:
            cupos_total += inscripciones[k][1]
    print(f"La cantidad de cupos del plan buscado es:{cupos_total}")

def busqueda_precio(p_min, p_max, planes, inscripciones):
    coincidencias = []
    for k in inscripciones.keys():
        precio_actual = inscripciones[k][0]
        cupos_disponibles = inscripciones[k][1]
        if p_min <= precio_actual <= p_max and cupos_disponibles > 0:
            NombrePlan = planes[k][0]
            coincidencias.append(f"{NombrePlan}--{k}")
    if len(coincidencias) > 0:
        coincidencias.sort()
        print(f"Los planes en el rango de precios son: {coincidencias}")
    else:
        print("No hay planes en ese rango de precios")

def buscar_codigo(codigo, inscripciones):
    return codigo.strip().upper() in inscripciones

def actualizar_precio(codigo, nuevo_precio, planes, inscripciones):
    codigo_limpio = codigo.strip().upper()
    if buscar_codigo(codigo_limpio, planes):
        inscripciones[codigo_limpio][0] = nuevo_precio
        return True
    return False

def eliminar_plan(codigo, planes, inscripciones):
    codigo_limpio = codigo.strip().upper()
    if buscar_codigo(codigo_limpio, inscripciones):
        del planes[codigo_limpio]
        del inscripciones[codigo_limpio]
        return True
    return False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
    codigo_limpio = codigo.strip().upper()
    if buscar_codigo(codigo_limpio, inscripciones):
        return False
    acceso_bool = acceso_piscina.strip().lower() == "s"
    clases_bool = incluye_clases.strip().lower() == "s"
    planes[codigo_limpio] = [nombre.strip(), tipo.strip().lower(), int(duracion), acceso_bool, clases_bool, horario.strip()]
    inscripciones[codigo_limpio] = [int(precio), int(cupos)]
    return True

planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15]
}   

def mostrar_menu():
    print("========MENÚ PRINCIPAL========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("===============================")

continuar = True
while continuar:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        tipo_ingresado = input("Ingrese el tipo de plan: ").lower()
        cupos_tipo(tipo_ingresado, planes, inscripciones)
    elif opcion == 2:
        while True:
            try:
                precio_minimo = int(input("Ingrese el precio minimo: "))
                if precio_minimo < 0:
                    print("Debe ingresar valores enteros")
                else:
                    break
            except ValueError:
                print("Debe ingresar valores enteros")
        while True:
            try:
                precio_maximo = int(input("Ingrese el precio maximo: "))
                if 0 > precio_maximo:
                    print("Debe ingresar valores enteros")
                elif precio_maximo < precio_minimo:
                    print("El precio maximo no puede ser menor al precio minimo")
                else:
                    break
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(precio_minimo, precio_maximo, planes, inscripciones)
        
    elif opcion == 3:
        rep = "s"
        while rep == "s":
            cod = input("Ingrese el codigo del plan: ").upper()
            nv_precio = False
            while nv_precio:
                nv_precio = int(input("Ingrese nuevo precio: "))
                if nv_precio <= 0:
                    print("Debe ingresar un valor entero positivo")
                else:
                    nv_precio = True

            if actualizar_precio(cod, nv_precio, planes, inscripciones):
                print("Precio actualizado")
            else:
                print("El codigo no existe")

            rep = input("¿Desea actualizar otro precio (s/n)?: ").lower()
            
    elif opcion == 4:
        cod = input("Ingrese el codigo del plan: ")
        if not validar_codigo(cod):
            print("No puede estar vacio")
        else:
            nom = input("Ingrese el nombre del plan: ")
            if not validar_nombre_plan(nom):
                print("No puede estar vacio")
            else:
                tip = input("Ingrese el tipo de plan (mensual/trimestral/anual): ")
                if not validar_tipo(tip):
                    print("Debe escoger uno de los tipos")
                else:
                    dur = int(input("Ingrese la duracion (meses): "))
                    if not validar_duracion_meses(dur):
                        print("Debe escoger una duracion")
                    else:
                        acc = input("¿El plan incluye acceso a piscina (s/n)?: ")
                        if not validar_acceso_piscina(acc):
                            print("Debe escoger 's' o 'n'")
                        else:
                            cla = input("¿El plan incluye acceso a clases grupales (s/n)?: ")
                            if not validar_incluye_clases(cla):
                                print("Debe escoger 's' o 'n'")
                            else:
                                hor = input("Ingrese la franja horaria del plan: ")
                                if not validar_horario(hor):
                                    print("No puede estar vacio")
                                else:
                                    pre = int(input("Ingrese el precio del plan: "))
                                    if not validar_precio(pre):
                                        print("Debe ingresar un numero entero positivo")
                                    else:
                                        cup = int(input("Ingrese el numero de cupos del plan: "))
                                        if not validar_cupos(cup):
                                            print("Debe ingresar un numero entero positivo")
                                        else:
                                            agregar_plan(cod, nom, tip, dur, acc, cla, hor, pre, cup, planes, inscripciones)
                                            print("Plan agregado")
            
    elif opcion == 5:
        cod_e = input("Ingrese el plan a eliminar: ").upper()
        
        if eliminar_plan(cod_e, planes, inscripciones):
            print("Plan eliminado")
        else:
            print("El codigo no existe")
    elif opcion == 6:
        print("Programa finalizado")
        continuar = False
