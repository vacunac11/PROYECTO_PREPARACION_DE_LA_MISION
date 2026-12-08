# ==============================================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCP0
# Integrantes: Sebastian Miguel Segura Arias, Sury Francinie Arias Delgado, Valeria Acuña Castillo
# Fecha de revisión: 06/12/2026
# Versión: 2
# Descripción: Sistema integrado que administra el ciclo completo de una misión
#              de exploración espacial.
# ==============================================================================

# Consumos diarios y reservas de la misión, en unidades ficticias.
CONSUMO_COMBUSTIBLE_DIA = 8
RESERVA_COMBUSTIBLE = 10
MARGEN_MINIMO = 10
CONSUMO_OXIGENO_TRIPULANTE_DIA = 2
EMERGENCIA_OXIGENO = 5
CONSUMO_ENERGIA_DIA = 5
ENERGIA_EXPLORACION = 10
CONSUMO_PROVISIONES_TRIPULANTE_DIA = 1
PROVISIONES_ADICIONALES = 3

# Riesgo según el menor margen de los cuatro recursos antes del lanzamiento.
RIESGO_CRITICO = "CRÍTICO"
RIESGO_MODERADO = "MODERADO"
RIESGO_BAJO = "BAJO"

# Estados posibles de la misión
ESTADO_SIN_PREPARAR = "Sin preparar"
ESTADO_PREPARADA = "Preparada"
ESTADO_AUTORIZADA = "Autorizada"
ESTADO_NO_AUTORIZADA = "No autorizada"
ESTADO_EN_DESTINO = "En destino"
ESTADO_FALLIDA = "Fallida"
ESTADO_REGRESO_POSIBLE = "Regreso posible"
ESTADO_VARADA = "Tripulación varada"

# Tipos de incidente que pueden ocurrir durante el viaje
INCIDENTE_NINGUNO = 1
INCIDENTE_FUGA_COMBUSTIBLE = 2
INCIDENTE_FUGA_OXIGENO = 3
INCIDENTE_FALLA_ENERGIA = 4
INCIDENTE_PERDIDA_PROVISIONES = 5

# Opciones de salida de los menús
OPCION_FINALIZAR = 11
OPCION_VOLVER = 4

# Las tuplas contienen pares clave-valor inmutables; dict() crea una ficha local al consultarlas.
DESTINOS = ("Luna", "Marte", "Europa")

INFO_DESTINOS = (
    (("nombre", "Luna"), ("diasIda", 3), ("diasRegreso", 3), ("valorCientifico", 30)),
    (("nombre", "Marte"), ("diasIda", 5), ("diasRegreso", 5), ("valorCientifico", 60)),
    (("nombre", "Europa"), ("diasIda", 7), ("diasRegreso", 7), ("valorCientifico", 90)),
)

ACTIVIDADES = (
    (("nombre", "Analizar terreno"), ("energia", 8), ("provisiones", 0), ("puntos", 10)),
    (("nombre", "Recolectar muestra"), ("energia", 12), ("provisiones", 2), ("puntos", 20)),
    (("nombre", "Realizar observación"), ("energia", 5), ("provisiones", 0), ("puntos", 8)),
)

OPCION_FINALIZAR_EXPLORACION = 4
INDICE_RECOLECTAR_MUESTRA = 1
ENERGIA_MINIMA_ACTIVIDAD = 5


# Funciones de entrada y validación
def leerEnteroPositivo(mensaje, minimo):
    """Lee un número entero desde el teclado y lo repite hasta que sea válido y mayor o igual que el mínimo.
    Parámetros: mensaje (str, texto de la solicitud), minimo (int, menor entero aceptado).
    Retorna: int, valor validado."""
    # Repetir la entrada hasta obtener una cantidad entera dentro del rango.
    while True:
        texto = input(mensaje).strip()
        if texto.isdecimal():
            try:
                numero = int(texto)
            except ValueError:
                print("El número ingresado es demasiado largo.")
                continue
            if numero >= minimo:
                return numero
            print(f"El valor debe ser mayor o igual que {minimo}.")
        else:
            print("Dato no válido. Ingrese un número entero.")


def leerOpcion(mensaje, maximo, error):
    """Pide un entero entre 1 y el máximo indicado.
    Parámetros: mensaje (str, texto de la solicitud), maximo (int, mayor opción válida),
                error (str, aviso para una opción fuera de rango).
    Retorna: int, opción entre 1 y maximo."""
    # La lectura valida el mínimo y aquí se comprueba el límite superior.
    while True:
        opcion = leerEnteroPositivo(mensaje, 1)
        if opcion <= maximo:
            return opcion
        print(error)


# Funciones de destinos: consulta, búsqueda y selección
def mostrarDestinos():
    """Muestra todos los destinos registrados con su información.
    Parámetros: ninguno.
    Retorna: None. Imprime las fichas de los destinos."""
    print("\n--- Destinos disponibles ---")
    # Enumerar las fichas en el mismo orden que las opciones del menú.
    for indice in range(len(INFO_DESTINOS)):
        destino = dict(INFO_DESTINOS[indice])
        print(
            f"{indice + 1}. {destino['nombre']} | Ida: {destino['diasIda']} días | "
            f"Regreso: {destino['diasRegreso']} días | "
            f"Valor científico: {destino['valorCientifico']} puntos"
        )


def buscarDestino(nombreBuscado):
    """Busca un destino por nombre mediante un recorrido secuencial.
    Parámetros: nombreBuscado (str, nombre escrito por el usuario).
    Retorna: int, índice de la primera coincidencia o -1 si no existe."""
    nombreNormalizado = nombreBuscado.strip().lower()
    indice = 0
    posicion = -1
    # El recorrido termina con la primera coincidencia o al agotar los nombres.
    while indice < len(DESTINOS) and posicion == -1:
        if DESTINOS[indice].lower() == nombreNormalizado:
            posicion = indice
        indice += 1
    return posicion


def consultarDestinos():
    """Muestra los destinos y permite buscar uno por nombre.
    Parámetros: ninguno.
    Retorna: None. Imprime el resultado de la consulta."""
    mostrarDestinos()
    nombreBuscado = input("\nIngrese el nombre del destino a buscar: ")
    posicion = buscarDestino(nombreBuscado)

    # La búsqueda devuelve una posición; esta rutina presenta el resultado.
    if posicion == -1:
        print(f"El destino '{nombreBuscado.strip()}' no se encuentra registrado.")
    else:
        destino = dict(INFO_DESTINOS[posicion])
        print(f"Destino encontrado: {destino['nombre']}")
        print(f"Viaje de ida: {destino['diasIda']} días")
        print(f"Viaje de regreso: {destino['diasRegreso']} días")
        print(f"Valor científico: {destino['valorCientifico']} puntos")


def seleccionarDestino():
    """Vincula cada opción del menú con la posición de su ficha de destino.
    Parámetros: ninguno.
    Retorna: int, índice del destino elegido en INFO_DESTINOS."""
    mostrarDestinos()
    # El usuario ve posiciones desde 1; las fichas de INFO_DESTINOS empiezan en 0.
    while True:
        opcion = leerEnteroPositivo("Seleccione el destino: ", 1)
        if opcion == 1:
            indiceDestino = 0
        elif opcion == 2:
            indiceDestino = 1
        elif opcion == 3:
            indiceDestino = 2
        else:
            print("Opción de destino no válida.")
            continue
        return indiceDestino


# Funciones de preparación y autorización (Avance 1 y Ej. 5)
def calcularRecursosRequeridos(diasViaje, tripulantes):
    """Calcula los recursos que necesita la misión.
    Parámetros: diasViaje (int, duración de la ida en días),
                tripulantes (int, número de personas a bordo).
    Retorna: dict, combustible de ida, regreso y total, oxígeno, energía y provisiones requeridos."""
    # Ida y vuelta duran lo mismo; la reserva se suma una sola vez.
    combustibleIda = diasViaje * CONSUMO_COMBUSTIBLE_DIA
    combustibleRegreso = combustibleIda
    return {
        "combustibleIda": combustibleIda,
        "combustibleRegreso": combustibleRegreso,
        "combustibleTotal": combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE,
        "oxigeno": diasViaje * tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA + EMERGENCIA_OXIGENO,
        "energia": diasViaje * CONSUMO_ENERGIA_DIA + ENERGIA_EXPLORACION,
        "provisiones": (
            diasViaje * tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA
            + PROVISIONES_ADICIONALES
        ),
    }


def prepararMision():
    """Solicita los datos de una nueva misión y crea su estado.
    Parámetros: ninguno.
    Retorna: dict, estado inicial con recursos, destino y contadores."""
    print("\n--- Preparar nueva misión ---")
    # Las misiones necesitan un nombre visible en el resumen y en la bitácora.
    nombre = input("Nombre de la misión: ").strip()
    while nombre == "":
        print("El nombre no puede quedar vacío.")
        nombre = input("Nombre de la misión: ").strip()

    # La tripulación y las existencias iniciales deben ser enteros positivos.
    tripulantes = leerEnteroPositivo("Cantidad de tripulantes: ", 1)
    indiceDestino = seleccionarDestino()
    destino = dict(INFO_DESTINOS[indiceDestino])
    combustible = leerEnteroPositivo("Combustible disponible: ", 1)
    oxigeno = leerEnteroPositivo("Oxígeno disponible: ", 1)
    energia = leerEnteroPositivo("Energía disponible: ", 1)
    provisiones = leerEnteroPositivo("Provisiones disponibles: ", 1)

    requeridos = calcularRecursosRequeridos(destino["diasIda"], tripulantes)

    # Cada misión comienza con sus propios recursos, acumuladores y estado.
    return {
        "nombre": nombre,
        "tripulantes": tripulantes,
        "destino": destino["nombre"],
        "diasViaje": destino["diasIda"],
        "combustible": combustible,
        "combustibleIda": requeridos["combustibleIda"],
        "combustibleRegreso": requeridos["combustibleRegreso"],
        "oxigeno": oxigeno,
        "energia": energia,
        "provisiones": provisiones,
        "diasTranscurridos": 0,
        "puntos": 0,
        "muestras": 0,
        "actividades": 0,
        "exploracionRealizada": False,
        "estado": ESTADO_PREPARADA,
        "diasSupervivencia": 0,
        "recursoCritico": "",
    }


def verificarCombustible(combustible, combustibleIda, combustibleRegreso):
    """Verifica si el combustible cubre ida, regreso y reserva, y advierte cuando el margen adicional es bajo.
    Parámetros: combustible (int, unidades disponibles),
                combustibleIda (int, combustible para llegar),
                combustibleRegreso (int, combustible para volver).
    Retorna: tuple (bool, int), suficiencia y margen de combustible."""
    # El margen se mide después de reservar combustible para ambos trayectos.
    combustibleTotal = combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE
    combustibleAdicional = combustible - combustibleTotal
    suficiente = combustible >= combustibleTotal

    print(f"Combustible disponible: {combustible} unidades")
    print(f"Combustible para llegar: {combustibleIda} unidades")
    print(f"Combustible para regresar: {combustibleRegreso} unidades")
    print(f"Reserva de combustible: {RESERVA_COMBUSTIBLE} unidades")
    print(f"Combustible total requerido: {combustibleTotal} unidades")
    print(f"Combustible adicional: {combustibleAdicional} unidades")

    # Distinguir un déficit de reserva de un déficit de combustible de regreso.
    if suficiente:
        if combustibleAdicional < MARGEN_MINIMO:
            print("Advertencia: el margen adicional de combustible es bajo.")
    elif combustible >= combustibleIda + combustibleRegreso:
        print("El combustible alcanza para ida y regreso, pero falta cubrir la reserva.")
    elif combustible >= combustibleIda:
        print("El combustible solo alcanza para llegar al destino, no para regresar.")
    else:
        print("El combustible no alcanza ni siquiera para llegar al destino.")

    return suficiente, combustibleAdicional


def verificarRecursosTripulacion(oxigeno, oxigenoRequerido, provisiones, provisionesRequeridas):
    """Verifica si hay oxígeno y provisiones para la tripulación.
    Parámetros: oxigeno (int, oxígeno disponible), oxigenoRequerido (int, oxígeno mínimo necesario),
                provisiones (int, provisiones disponibles),
                provisionesRequeridas (int, provisiones mínimas).
    Retorna: bool, True si alcanzan ambos recursos."""
    # La tripulación necesita suficiente oxígeno y alimento simultáneamente.
    abastecida = oxigeno >= oxigenoRequerido and provisiones >= provisionesRequeridas

    if abastecida:
        print("La nave posee recursos suficientes para la tripulación.")
    else:
        print("La nave no posee recursos suficientes para la tripulación.")

    return abastecida


def determinarNivelRiesgo(combustibleAdicional, tripulacionAbastecida, margenesSoporte=()):
    """Clasifica los márgenes de recursos antes del lanzamiento.
    Parámetros: combustibleAdicional (int, margen tras cubrir ida, vuelta y reserva),
                tripulacionAbastecida (bool, indica si alcanzan oxígeno y provisiones),
                margenesSoporte (tuple, excedentes de oxígeno, energía y provisiones).
    Retorna: str, nivel CRÍTICO, MODERADO o BAJO."""
    # Cualquier insuficiencia tiene prioridad sobre un margen pequeño.
    if not tripulacionAbastecida:
        return RIESGO_CRITICO
    nivelRiesgo = RIESGO_BAJO
    for margen in (combustibleAdicional,) + margenesSoporte:
        if margen < 0:
            return RIESGO_CRITICO
        if margen < MARGEN_MINIMO:
            nivelRiesgo = RIESGO_MODERADO
    return nivelRiesgo


def autorizarLanzamiento(mision, bitacora):
    """Evalúa todas las condiciones de lanzamiento, actualiza el estado de la misión y registra el resultado en la bitácora.
    Parámetros: mision (dict, estado de la misión), bitacora (list, eventos cronológicos).
    Retorna: bool, decisión de lanzamiento. Actualiza mision y bitacora."""
    # Usar la misma planificación que se calculó al preparar la misión.
    requeridos = calcularRecursosRequeridos(mision["diasViaje"], mision["tripulantes"])

    print(f"\n--- Evaluación de lanzamiento: {mision['nombre']} ---")
    print(
        f"Destino: {mision['destino']} | Tripulantes: {mision['tripulantes']} | "
        f"Duración del viaje de ida: {mision['diasViaje']} días"
    )
    print(f"Oxígeno requerido: {requeridos['oxigeno']} | disponible: {mision['oxigeno']}")
    print(f"Energía requerida: {requeridos['energia']} | disponible: {mision['energia']}")
    print(
        f"Provisiones requeridas: {requeridos['provisiones']} | "
        f"disponibles: {mision['provisiones']}"
    )

    # Comprobar combustible, soporte de tripulación y energía antes de decidir.
    combustibleSuficiente, combustibleAdicional = verificarCombustible(
        mision["combustible"], requeridos["combustibleIda"], requeridos["combustibleRegreso"]
    )
    tripulacionAbastecida = verificarRecursosTripulacion(
        mision["oxigeno"],
        requeridos["oxigeno"],
        mision["provisiones"],
        requeridos["provisiones"],
    )
    energiaSuficiente = mision["energia"] >= requeridos["energia"]
    if not energiaSuficiente:
        print("La energía disponible no es suficiente.")

    # El riesgo considera también los excedentes de los tres recursos de soporte.
    margenesSoporte = (
        mision["oxigeno"] - requeridos["oxigeno"],
        mision["energia"] - requeridos["energia"],
        mision["provisiones"] - requeridos["provisiones"],
    )
    nivelRiesgo = determinarNivelRiesgo(combustibleAdicional, tripulacionAbastecida, margenesSoporte)
    print(f"Nivel de riesgo: {nivelRiesgo}")

    # Las cuatro existencias deben cubrir sus mínimos para autorizar el lanzamiento.
    autorizado = combustibleSuficiente and tripulacionAbastecida and energiaSuficiente
    if autorizado:
        mision["estado"] = ESTADO_AUTORIZADA
        print("Lanzamiento autorizado.")
        bitacora.append(f"Lanzamiento autorizado. Riesgo {nivelRiesgo}.")
    else:
        mision["estado"] = ESTADO_NO_AUTORIZADA
        print("Lanzamiento no autorizado. La misión debe ser revisada.")
        bitacora.append("Lanzamiento no autorizado.")

    return autorizado


# Funciones de viaje e incidentes (Ejercicio 6)
def seleccionarIncidente(diasViaje):
    """Permite indicar si ocurre una situación durante el viaje, en qué día y cuántas unidades se pierden.
    Parámetros: diasViaje (int, duración de la ida en días).
    Retorna: dict, tipo de incidente, día de ocurrencia y cantidad perdida."""
    print("\n¿Ocurre alguna situación durante el viaje?")
    print("1. Ninguna")
    print("2. Fuga de combustible")
    print("3. Fuga de oxígeno")
    print("4. Falla de energía")
    print("5. Pérdida de provisiones")
    tipo = leerOpcion("Seleccione una opción: ", INCIDENTE_PERDIDA_PROVISIONES, "Opción no válida.")
    # Un viaje sin incidente utiliza cero para el día y las unidades perdidas.
    incidente = {"tipo": tipo, "dia": 0, "cantidad": 0}
    if tipo != INCIDENTE_NINGUNO:
        incidente["dia"] = leerOpcion(
            f"Día en que ocurre (1 a {diasViaje}): ", diasViaje, "Día fuera del rango del viaje."
        )
        incidente["cantidad"] = leerEnteroPositivo("Unidades perdidas: ", 1)

    return incidente


def simularViaje(mision, bitacora):
    """Simula el viaje día por día, verificando los recursos antes de consumirlos y vigilando el combustible de regreso.
    Parámetros: mision (dict, estado de la misión), bitacora (list, eventos cronológicos).
    Retorna: bool, indica si llegó al destino. Actualiza recursos, días, estado y bitácora."""
    incidente = seleccionarIncidente(mision["diasViaje"])
    # Las cantidades diarias dependen del tamaño de la tripulación.
    consumos = {
        "combustible": CONSUMO_COMBUSTIBLE_DIA,
        "oxigeno": mision["tripulantes"] * CONSUMO_OXIGENO_TRIPULANTE_DIA,
        "energia": CONSUMO_ENERGIA_DIA,
        "provisiones": mision["tripulantes"] * CONSUMO_PROVISIONES_TRIPULANTE_DIA,
    }
    recursosIncidente = {
        INCIDENTE_FUGA_COMBUSTIBLE: "combustible", INCIDENTE_FUGA_OXIGENO: "oxigeno",
        INCIDENTE_FALLA_ENERGIA: "energia", INCIDENTE_PERDIDA_PROVISIONES: "provisiones",
    }
    nombres = {"combustible": "combustible", "oxigeno": "oxígeno",
               "energia": "energía", "provisiones": "provisiones"}
    # Controlar los días completados y registrar una sola advertencia por viaje.
    diaActual = 0
    puedeContinuar = True
    regresoAdvertido = False

    print(f"\n--- Viaje hacia {mision['destino']} ---")
    # Simular un día completo solo si se puede cubrir todo su consumo.
    while diaActual < mision["diasViaje"] and puedeContinuar:
        diaSiguiente = diaActual + 1

        # Aplicar la pérdida antes de comprobar los recursos del día.
        if incidente["tipo"] != INCIDENTE_NINGUNO and incidente["dia"] == diaSiguiente:
            recurso = recursosIncidente[incidente["tipo"]]
            nombreRecurso = nombres[recurso]
            perdida = incidente["cantidad"]
            if perdida > mision[recurso]:
                perdida = mision[recurso]
            mision[recurso] -= perdida
            print(
                f"¡Incidente en el día {diaSiguiente}! "
                f"Se perdieron {perdida} unidades de {nombreRecurso}."
            )
            bitacora.append(f"Incidente día {diaSiguiente}: pérdida de {perdida} de {nombreRecurso}.")

        # Identificar todos los faltantes antes de descontar cualquier recurso.
        faltantes = [recurso for recurso, consumo in consumos.items() if mision[recurso] < consumo]
        if not faltantes:
            # Avisar antes de gastar el combustible necesario para completar la ida y la vuelta.
            combustibleNecesario = (
                (mision["diasViaje"] - diaActual) * CONSUMO_COMBUSTIBLE_DIA
                + mision["combustibleRegreso"]
            )
            if mision["combustible"] < combustibleNecesario and not regresoAdvertido:
                print("Advertencia: el combustible de regreso está comprometido.")
                bitacora.append("Advertencia: combustible de regreso comprometido.")
                regresoAdvertido = True

            for recurso, consumo in consumos.items():
                mision[recurso] -= consumo
            diaActual = diaSiguiente
            mision["diasTranscurridos"] = diaActual
            print(
                f"Día {diaActual} | Combustible: {mision['combustible']} | "
                f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | "
                f"Provisiones: {mision['provisiones']}"
            )
            bitacora.append(f"Día {diaActual} completado.")

        else:
            puedeContinuar = False
            print(f"Viaje interrumpido en el día {diaSiguiente}.")
            for recurso in faltantes:
                print(f"Recurso insuficiente: {nombres[recurso]}")
            print(f"Días completados: {diaActual}")

    # Registrar la llegada o el día en que se interrumpió la ida.
    llego = puedeContinuar
    if llego:
        mision["estado"] = ESTADO_EN_DESTINO
        print(f"La nave llegó al destino en {diaActual} días.")
        bitacora.append(f"{mision['destino']} alcanzado.")
    else:
        mision["estado"] = ESTADO_FALLIDA
        bitacora.append(f"Viaje interrumpido en el día {diaActual + 1}. Misión fallida.")

    return llego


# Funciones de exploración (Ejercicio 7)
def realizarActividad(mision, actividad, puntuaciones, bitacora):
    """Ejecuta una actividad si hay energía y provisiones suficientes.
    Parámetros: mision (dict, estado de la misión),
                actividad (dict o tuple de pares, costos y puntos de la actividad),
                puntuaciones (list, puntos obtenidos por actividad),
                bitacora (list, eventos cronológicos).
    Retorna: bool, indica si se realizó y registró la actividad."""
    # Leer la ficha local y comprobar los costos antes de modificar recursos y puntuación.
    actividad = dict(actividad)
    realizada = (
        mision["energia"] >= actividad["energia"]
        and mision["provisiones"] >= actividad["provisiones"]
    )

    # Solo las actividades completadas aportan puntos y consumen recursos.
    if realizada:
        mision["energia"] -= actividad["energia"]
        mision["provisiones"] -= actividad["provisiones"]
        mision["actividades"] += 1
        mision["puntos"] += actividad["puntos"]
        puntuaciones.append(actividad["puntos"])
        print(f"Actividad realizada: {actividad['nombre']}. Puntos obtenidos: {actividad['puntos']}")
        bitacora.append(f"{actividad['nombre']} realizada (+{actividad['puntos']} puntos).")
    else:
        print("Recursos insuficientes para realizar la actividad.")

    return realizada


def ejecutarExploracion(mision, puntuaciones, bitacora):
    """Presenta el menú de actividades mientras se cumplan las tres condiciones de permanencia.
    Parámetros: mision (dict, estado de la misión),
                puntuaciones (list, puntos obtenidos por actividad),
                bitacora (list, eventos cronológicos).
    Retorna: int, cantidad de actividades completadas en esta sesión."""
    # Los intentos y los logros son contadores distintos.
    actividadesSesion = 0
    finalizar = False
    intentos = 0

    print(f"\n--- Exploración en {mision['destino']} ---")
    limiteActividades = leerEnteroPositivo("Máximo de actividades a intentar: ", 1)
    # La observación cuesta la energía mínima y no requiere provisiones.
    while not finalizar and intentos < limiteActividades and mision["energia"] >= ENERGIA_MINIMA_ACTIVIDAD:
        print(f"\nEnergía: {mision['energia']} | Provisiones: {mision['provisiones']}")
        for indice in range(len(ACTIVIDADES)):
            actividad = dict(ACTIVIDADES[indice])
            print(
                f"{indice + 1}. {actividad['nombre']} (energía {actividad['energia']}, "
                f"provisiones {actividad['provisiones']}, puntos {actividad['puntos']})"
            )
        print(f"{OPCION_FINALIZAR_EXPLORACION}. Finalizar exploración")
        opcion = leerEnteroPositivo("Seleccione una actividad: ", 0)

        # Una actividad válida consume un intento; un error de menú no lo consume.
        match opcion:
            case 1 | 2 | 3:
                indiceActividad = opcion - 1
                intentos += 1
                realizada = realizarActividad(
                    mision, ACTIVIDADES[indiceActividad], puntuaciones, bitacora
                )
                if realizada:
                    actividadesSesion += 1
                    if indiceActividad == INDICE_RECOLECTAR_MUESTRA:
                        mision["muestras"] += 1
                        bitacora.append("Muestra recolectada.")
            case 4:
                finalizar = True
            case _:
                print("Opción no válida.")

    if not finalizar and mision["energia"] < ENERGIA_MINIMA_ACTIVIDAD:
        print("No queda energía para ninguna actividad. La exploración finaliza.")
    elif not finalizar and intentos == limiteActividades:
        print("Se alcanzó el límite de intentos de exploración.")

    # Cerrar la sesión para impedir explorar dos veces el mismo destino.
    mision["exploracionRealizada"] = True
    bitacora.append("Exploración finalizada.")
    print("\n--- Resumen de la exploración ---")
    print(f"Actividades realizadas: {mision['actividades']}")
    print(f"Muestras recolectadas: {mision['muestras']}")
    print(f"Puntos científicos: {mision['puntos']}")
    print(f"Energía restante: {mision['energia']} unidades")
    print(f"Provisiones restantes: {mision['provisiones']} unidades")

    return actividadesSesion


# Funciones de regreso y supervivencia (Ejercicio 8)
def verificarCombustibleRegreso(combustible, combustibleRegreso):
    """Determina si el combustible alcanza para regresar.
    Parámetros: combustible (int, unidades disponibles),
                combustibleRegreso (int, combustible para volver).
    Retorna: tuple (bool, int), regreso posible y saldo estimado de combustible."""
    # El saldo puede ser negativo y expresa el faltante; la verificación no gasta combustible.
    return combustible >= combustibleRegreso, combustible - combustibleRegreso


def calcularDiasSupervivencia(tripulantes, oxigeno, provisiones, energia):
    """Calcula los días completos disponibles e identifica todos los recursos limitantes.
    Parámetros: tripulantes (int, número de personas a bordo), oxigeno (int, oxígeno disponible),
                provisiones (int, provisiones disponibles), energia (int, energía disponible).
    Retorna: tuple (int, str), días completos y nombres de los recursos críticos."""
    # La división entera cuenta únicamente días de soporte completos.
    diasPorRecurso = (
        ("oxígeno", oxigeno // (tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA)),
        ("provisiones", provisiones // (tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA)),
        ("energía", energia // CONSUMO_ENERGIA_DIA),
    )
    diasSupervivencia = diasPorRecurso[0][1]
    criticos = []
    # Un mínimo nuevo reemplaza la lista; un empate conserva todos los nombres.
    for nombre, dias in diasPorRecurso:
        if dias < diasSupervivencia:
            diasSupervivencia = dias
            criticos = [nombre]
        elif dias == diasSupervivencia:
            criticos.append(nombre)
    return diasSupervivencia, ", ".join(criticos)


def evaluarRegreso(mision, bitacora):
    """Verifica el regreso y registra la supervivencia cuando la tripulación queda varada.
    Parámetros: mision (dict, estado de la misión), bitacora (list, eventos cronológicos).
    Retorna: bool, indica si la nave puede volver. Actualiza mision y bitacora."""
    # Comparar el saldo real con el combustible de vuelta reservado desde la preparación.
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"]
    )
    # Mostrar ambas cantidades permite comprobar el resultado de la comparación.
    print("\n--- Verificación del regreso ---")
    print(f"Combustible disponible: {mision['combustible']} unidades")
    print(f"Combustible requerido para regresar: {mision['combustibleRegreso']} unidades")
    if regresoPosible:
        mision["estado"] = ESTADO_REGRESO_POSIBLE
        print("Estado de regreso: REGRESO POSIBLE")
        print(f"Combustible después del regreso: {combustibleDespues} unidades")
        bitacora.append("Combustible de regreso verificado.")
    else:
        mision["estado"] = ESTADO_VARADA
        print("Estado de regreso: REGRESO NO POSIBLE")
        print("La tripulación ha quedado varada.")
        # Guardar el pronóstico permite consultarlo en el resumen final.
        diasSupervivencia, recursoCritico = calcularDiasSupervivencia(
            mision["tripulantes"], mision["oxigeno"], mision["provisiones"], mision["energia"]
        )
        mision["diasSupervivencia"] = diasSupervivencia
        mision["recursoCritico"] = recursoCritico
        cantidadCriticos = recursoCritico.count(",") + 1
        print(f"Días estimados de supervivencia: {diasSupervivencia}")
        print(f"Recursos críticos ({cantidadCriticos}): {recursoCritico}")
        bitacora.extend([
            "Combustible de regreso insuficiente.", "Tripulación varada.",
            f"Supervivencia estimada: {diasSupervivencia} días. Recursos críticos: {recursoCritico}.",
        ])
    return regresoPosible


# Funciones de resultados científicos (estadísticas y ordenamiento)
def calcularEstadisticas(puntuaciones):
    """Calcula cantidad, total, promedio, mayor y menor puntuación con recorridos propios (sin sum, min ni max).
    Parámetros: puntuaciones (list, puntos obtenidos por actividad).
    Retorna: dict, cantidad, total, promedio, mayor y menor puntuación."""
    # La lista vacía conserva totales en cero y evita dividir entre cero.
    cantidad = len(puntuaciones)
    total = 0
    mayor = 0
    menor = 0
    promedio = 0.0

    if cantidad > 0:
        mayor = puntuaciones[0]
        menor = puntuaciones[0]
        # Acumular el total y comparar los extremos en una sola pasada.
        for puntaje in puntuaciones:
            total += puntaje
            if puntaje > mayor:
                mayor = puntaje
            if puntaje < menor:
                menor = puntaje
        promedio = total / cantidad

    return {
        "cantidad": cantidad,
        "total": total,
        "promedio": promedio,
        "mayor": mayor,
        "menor": menor,
    }


def ordenarPuntuaciones(puntuaciones, ascendente):
    """Ordena una copia de las puntuaciones con el método de burbuja.
    Parámetros: puntuaciones (list, puntos obtenidos por actividad),
                ascendente (bool, indica si se ordena de menor a mayor).
    Retorna: list, copia ordenada de los puntajes."""
    # La copia conserva el orden cronológico de los puntajes originales.
    ordenadas = list(puntuaciones)
    cantidad = len(ordenadas)
    # En cada pasada queda colocado un elemento más al final de la copia.
    for pasada in range(cantidad - 1):
        for indice in range(cantidad - 1 - pasada):
            if ascendente:
                debeIntercambiar = ordenadas[indice] > ordenadas[indice + 1]
            else:
                debeIntercambiar = ordenadas[indice] < ordenadas[indice + 1]
            if debeIntercambiar:
                temporal = ordenadas[indice]
                ordenadas[indice] = ordenadas[indice + 1]
                ordenadas[indice + 1] = temporal

    return ordenadas


def mostrarResultadosCientificos(puntuaciones):
    """Submenú para ver estadísticas y ordenar las puntuaciones.
    Parámetros: puntuaciones (list, puntos obtenidos por actividad).
    Retorna: None. Muestra estadísticas y vistas ordenadas."""
    opcion = 0
    # Permitir varias consultas sin volver a introducir las puntuaciones.
    while opcion != OPCION_VOLVER:
        print("\n--- Resultados científicos ---")
        print("1. Ver puntuaciones y estadísticas")
        print("2. Ordenar de menor a mayor")
        print("3. Ordenar de mayor a menor")
        print("4. Volver al menú principal")
        opcion = leerEnteroPositivo("Seleccione una opción: ", 0)

        match opcion:
            case 1:
                estadisticas = calcularEstadisticas(puntuaciones)
                if estadisticas["cantidad"] == 0:
                    print("No se han realizado actividades científicas.")
                else:
                    print(f"Puntuaciones: {puntuaciones}")
                    print(f"Cantidad de actividades: {estadisticas['cantidad']}")
                    print(f"Total de puntos: {estadisticas['total']}")
                    print(f"Promedio por actividad: {estadisticas['promedio']:.2f}")
                    print(f"Mayor puntuación: {estadisticas['mayor']}")
                    print(f"Menor puntuación: {estadisticas['menor']}")
            case 2:
                print(f"Menor a mayor: {ordenarPuntuaciones(puntuaciones, True)}")
            case 3:
                print(f"Mayor a menor: {ordenarPuntuaciones(puntuaciones, False)}")
            case 4:
                print("Volviendo al menú principal.")
            case _:
                print("Opción no válida.")


def haLlegadoAlDestino(mision):
    """Indica si la nave ya alcanzó el destino según su estado.
    Parámetros: mision (dict, estado de la misión).
    Retorna: bool, indica si la nave alcanzó el destino."""
    # Los estados de regreso también implican que la nave alcanzó el destino.
    return mision["estado"] in (ESTADO_EN_DESTINO, ESTADO_REGRESO_POSIBLE, ESTADO_VARADA)


# Funciones de consulta: estado, bitácora y resumen final
def mostrarEstadoMision(mision):
    """Muestra el estado actual de la misión.
    Parámetros: mision (dict, estado de la misión).
    Retorna: None. Muestra los datos actuales."""
    # Reunir los recursos y contadores actuales en una sola consulta.
    print("\n--- Estado de la misión ---")
    print(
        f"Misión: {mision['nombre']} | Destino: {mision['destino']} | "
        f"Tripulantes: {mision['tripulantes']}"
    )
    print(f"Estado actual: {mision['estado']}")
    print(f"Días transcurridos: {mision['diasTranscurridos']} de {mision['diasViaje']}")
    print(
        f"Combustible: {mision['combustible']} | Requerido para llegar: "
        f"{mision['combustibleIda']} | Requerido para regresar: {mision['combustibleRegreso']}"
    )
    print(
        f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | "
        f"Provisiones: {mision['provisiones']}"
    )
    print(f"Puntos científicos: {mision['puntos']} | Muestras: {mision['muestras']}")
    if mision["estado"] == ESTADO_VARADA:
        print(f"Días estimados de supervivencia: {mision['diasSupervivencia']}")


def mostrarBitacora(bitacora):
    """Muestra los eventos de la bitácora numerados en orden.
    Parámetros: bitacora (list, eventos cronológicos).
    Retorna: None. Imprime la lista numerada."""
    print("\n--- Bitácora de la misión ---")
    if len(bitacora) == 0:
        print("La bitácora está vacía.")
    # Numerar desde uno y conservar el orden de inserción de los eventos.
    for indice in range(len(bitacora)):
        print(f"{indice + 1}. {bitacora[indice]}")


def determinarEstadoFinal(mision):
    """Aplica las cuatro definiciones de resultado de la consigna.
    Parámetros: mision (dict, estado de la misión).
    Retorna: str, clasificación o aviso si el caso carece de categoría en la consigna."""
    # Una misión que se interrumpió durante la ida nunca llegó al destino.
    if not haLlegadoAlDestino(mision):
        return "Misión fallida"
    regresoPosible, _ = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"]
    )
    if mision["actividades"] > 0:
        if regresoPosible:
            return "Misión exitosa"
        return "Misión parcialmente exitosa"
    if regresoPosible:
        return "Misión sin exploración"
    # La tabla de la sección 7.11 no asigna una categoría a esta combinación.
    return "Sin clasificación definida en la consigna (tripulación varada sin actividades)"


def mostrarResumenFinal(mision):
    """Muestra el resumen final con misión, recursos, exploración, regreso y estado final.
    Parámetros: mision (dict, estado de la misión).
    Retorna: None. Muestra la clasificación y el balance de recursos."""
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"]
    )

    # Agrupar la salida según las cuatro secciones de la consigna.
    print("\n========== RESUMEN FINAL DE LA MISIÓN ==========")
    print("[Misión]")
    print(
        f"Nombre: {mision['nombre']} | Destino: {mision['destino']} | "
        f"Tripulantes: {mision['tripulantes']}"
    )
    print(
        f"Duración prevista: {mision['diasViaje']} días | "
        f"Días completados: {mision['diasTranscurridos']}"
    )
    print("[Recursos]")
    print(
        f"Combustible restante: {mision['combustible']} | Requerido para regresar: "
        f"{mision['combustibleRegreso']} | Diferencia: {combustibleDespues}"
    )
    print(
        f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | "
        f"Provisiones: {mision['provisiones']}"
    )
    print("[Exploración]")
    print(
        f"Actividades: {mision['actividades']} | Muestras: {mision['muestras']} | "
        f"Puntos científicos: {mision['puntos']}"
    )
    print("[Regreso]")
    # Distinguir una ida interrumpida de un regreso imposible.
    if not haLlegadoAlDestino(mision):
        print("La nave no alcanzó el destino.")
    elif regresoPosible:
        print(
            f"Combustible requerido: {mision['combustibleRegreso']} | Disponible: "
            f"{mision['combustible']} | Después del regreso: {combustibleDespues}"
        )
    else:
        if mision["estado"] == ESTADO_VARADA:
            diasSupervivencia = mision["diasSupervivencia"]
            recursoCritico = mision["recursoCritico"]
        else:
            # El resumen también se puede consultar antes de verificar el regreso.
            diasSupervivencia, recursoCritico = calcularDiasSupervivencia(
                mision["tripulantes"], mision["oxigeno"], mision["provisiones"], mision["energia"]
            )
        print("La tripulación está varada.")
        print(
            f"Días estimados de supervivencia: {diasSupervivencia} | "
            f"Recurso limitante: {recursoCritico}"
        )
    print(f"ESTADO FINAL: {determinarEstadoFinal(mision)}")


# Programa principal: menú y coordinación del sistema
def main():
    """Coordina el sistema mediante el menú principal y controla el orden de las operaciones con el estado de la misión.
    Parámetros: ninguno.
    Retorna: None. Finaliza al salir del menú."""
    # Cada ejecución conserva su misión y sus listas en variables locales.
    mision = {"estado": ESTADO_SIN_PREPARAR}
    bitacora = []
    puntuaciones = []
    opcion = 0

    print("=== MISIÓN ÓRBITA - Simulador de exploración espacial ===")
    # Mantener disponible el menú hasta que el usuario elija finalizar.
    while opcion != OPCION_FINALIZAR:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Preparar nueva misión")
        print("2. Consultar estado de la misión")
        print("3. Evaluar condiciones de lanzamiento")
        print("4. Iniciar viaje")
        print("5. Realizar exploración")
        print("6. Verificar condiciones para el regreso")
        print("7. Consultar bitácora")
        print("8. Consultar resultados científicos")
        print("9. Consultar y buscar destinos")
        print("10. Resumen final de la misión")
        print("11. Finalizar programa")
        opcion = leerEnteroPositivo("Seleccione una opción: ", 0)
        hayMision = mision["estado"] != ESTADO_SIN_PREPARAR

        # Cada acción consulta el estado antes de iniciar o repetir una etapa.
        match opcion:
            case 1:
                mision = prepararMision()
                bitacora = []
                puntuaciones = []
                bitacora.append(f"Misión creada: {mision['nombre']} hacia {mision['destino']}.")
                print("Misión preparada correctamente.")
            case 2:
                if hayMision:
                    mostrarEstadoMision(mision)
                else:
                    print("No hay una misión preparada.")
            case 3:
                if not hayMision:
                    print("Primero debe preparar una misión.")
                elif mision["estado"] in (ESTADO_PREPARADA, ESTADO_NO_AUTORIZADA, ESTADO_AUTORIZADA):
                    autorizarLanzamiento(mision, bitacora)
                else:
                    print("La misión ya fue lanzada.")
            case 4:
                if not hayMision:
                    print("No se puede viajar: primero debe preparar una misión.")
                elif mision["estado"] == ESTADO_AUTORIZADA:
                    simularViaje(mision, bitacora)
                elif mision["estado"] in (ESTADO_PREPARADA, ESTADO_NO_AUTORIZADA):
                    print("No se puede viajar: el lanzamiento no ha sido autorizado.")
                else:
                    print("La misión ya realizó su viaje. No se puede iniciar nuevamente.")
            case 5:
                if not hayMision or not haLlegadoAlDestino(mision):
                    print("No se puede explorar: la nave todavía no ha alcanzado el destino.")
                elif mision["exploracionRealizada"]:
                    print("La exploración de este destino ya fue realizada.")
                else:
                    ejecutarExploracion(mision, puntuaciones, bitacora)
                    evaluarRegreso(mision, bitacora)
            case 6:
                if hayMision and haLlegadoAlDestino(mision):
                    evaluarRegreso(mision, bitacora)
                else:
                    print("El regreso solo se verifica cuando la nave está en el destino.")
            case 7:
                mostrarBitacora(bitacora)
            case 8:
                mostrarResultadosCientificos(puntuaciones)
            case 9:
                consultarDestinos()
            case 10:
                if not hayMision:
                    print("No hay una misión preparada.")
                elif haLlegadoAlDestino(mision) or mision["estado"] == ESTADO_FALLIDA:
                    mostrarResumenFinal(mision)
                else:
                    print("La misión todavía no ha viajado; no existe un resultado final.")
            case 11:
                print("Programa finalizado. ¡Hasta la próxima misión!")
            case _:
                print("Opción no válida. Intente de nuevo.")


# Único punto de ejecución del sistema
if __name__ == "__main__":
    main()