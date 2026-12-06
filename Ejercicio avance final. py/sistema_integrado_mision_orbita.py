# ==============================================================================
# Archivo: sistema_integrado_mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCPO
# Integrantes: Sebastian Miguel Segura Arias, Sury Francinie Arias Delgado, Valeria Acuña Castillo
# Fecha: 15/12/2026
# Versión: 1
# Descripción: Sistema integrado que administra el ciclo completo de una misión
#              de exploración espacial.
# ==============================================================================

CONSUMO_COMBUSTIBLE_DIA = 8
RESERVA_COMBUSTIBLE = 10
MARGEN_COMBUSTIBLE_MINIMO = 10
CONSUMO_OXIGENO_TRIPULANTE_DIA = 2
EMERGENCIA_OXIGENO = 5
CONSUMO_ENERGIA_DIA = 5
ENERGIA_EXPLORACION = 10
CONSUMO_PROVISIONES_TRIPULANTE_DIA = 1
PROVISIONES_ADICIONALES = 3

# Niveles de riesgo según el margen de combustible
RIESGO_ALTO = "ALTO"
RIESGO_MEDIO = "MEDIO"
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

# Estructuras de datos fijas (no se modifican durante la ejecución)
DESTINOS = ("Luna", "Marte", "Europa")

INFO_DESTINOS = (
    {"nombre": "Luna", "diasIda": 3, "diasRegreso": 3, "valorCientifico": 30},
    {"nombre": "Marte", "diasIda": 5, "diasRegreso": 5, "valorCientifico": 60},
    {"nombre": "Europa", "diasIda": 7, "diasRegreso": 7, "valorCientifico": 90},
)

ACTIVIDADES = (
    {"nombre": "Analizar terreno", "energia": 8, "provisiones": 0, "puntos": 10},
    {"nombre": "Recolectar muestra", "energia": 12, "provisiones": 2, "puntos": 20},
    {"nombre": "Realizar observación", "energia": 5, "provisiones": 0, "puntos": 8},
)

OPCION_FINALIZAR_EXPLORACION = 4
INDICE_RECOLECTAR_MUESTRA = 1
ENERGIA_MINIMA_ACTIVIDAD = 5


# Funciones de entrada y validación
def leerEnteroPositivo(mensaje, minimo):
    """Lee un número entero desde el teclado y lo repite hasta que sea válido y mayor o igual que el mínimo."""
    while True:
        texto = input(mensaje).strip()
        if texto.isdigit():
            numero = int(texto)
            if numero >= minimo:
                return numero
            print(f"El valor debe ser mayor o igual que {minimo}.")
        else:
            print("Dato no válido. Ingrese un número entero.")


def leerOpcion(mensaje, maximo, error):
    """Pide un entero entre 1 y el máximo indicado."""
    while True:
        opcion = leerEnteroPositivo(mensaje, 1)
        if opcion <= maximo:
            return opcion
        print(error)


# Funciones de destinos: consulta, búsqueda y selección
def mostrarDestinos():
    """Muestra todos los destinos registrados con su información."""
    print("\n--- Destinos disponibles ---")
    for indice, destino in enumerate(INFO_DESTINOS):
        print(
            f"{indice + 1}. {destino['nombre']} | Ida: {destino['diasIda']} días | "
            f"Regreso: {destino['diasRegreso']} días | "
            f"Valor científico: {destino['valorCientifico']} puntos"
        )


def buscarDestino(nombreBuscado):
    """Busca un destino por nombre con búsqueda secuencial (sin usar in ni index), sin distinguir mayúsculas."""
    nombreNormalizado = nombreBuscado.strip().lower()
    for indice, nombre in enumerate(DESTINOS):
        if nombre.lower() == nombreNormalizado:
            return indice
    return -1


def consultarDestinos():
    """Muestra los destinos y permite buscar uno por nombre."""
    mostrarDestinos()
    nombreBuscado = input("\nIngrese el nombre del destino a buscar: ")
    posicion = buscarDestino(nombreBuscado)

    if posicion == -1:
        print(f"El destino '{nombreBuscado.strip()}' no se encuentra registrado.")
    else:
        destino = INFO_DESTINOS[posicion]
        print(f"Destino encontrado: {destino['nombre']}")
        print(f"Viaje de ida: {destino['diasIda']} días")
        print(f"Viaje de regreso: {destino['diasRegreso']} días")
        print(f"Valor científico: {destino['valorCientifico']} puntos")


def seleccionarDestino():
    """Muestra los destinos y pide al usuario elegir uno válido."""
    mostrarDestinos()
    return leerOpcion("Seleccione el destino: ", len(DESTINOS), "Opción de destino no válida.") - 1


# Funciones de preparación y autorización (Avance 1 y Ej. 5)
def calcularRecursosRequeridos(diasViaje, tripulantes):
    """Calcula los recursos que necesita la misión."""
    combustibleIda = diasViaje * CONSUMO_COMBUSTIBLE_DIA
    return {
        "combustibleIda": combustibleIda,
        "combustibleRegreso": combustibleIda,
        "combustibleTotal": 2 * combustibleIda + RESERVA_COMBUSTIBLE,
        "oxigeno": diasViaje * tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA + EMERGENCIA_OXIGENO,
        "energia": diasViaje * CONSUMO_ENERGIA_DIA + ENERGIA_EXPLORACION,
        "provisiones": (
            diasViaje * tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA
            + PROVISIONES_ADICIONALES
        ),
    }


def prepararMision():
    """Solicita los datos de una nueva misión y crea su estado."""
    print("\n--- Preparar nueva misión ---")
    nombre = input("Nombre de la misión: ").strip()
    while nombre == "":
        print("El nombre no puede quedar vacío.")
        nombre = input("Nombre de la misión: ").strip()

    tripulantes = leerEnteroPositivo("Cantidad de tripulantes: ", 1)
    indiceDestino = seleccionarDestino()
    destino = INFO_DESTINOS[indiceDestino]
    combustible = leerEnteroPositivo("Combustible disponible: ", 0)
    oxigeno = leerEnteroPositivo("Oxígeno disponible: ", 0)
    energia = leerEnteroPositivo("Energía disponible: ", 0)
    provisiones = leerEnteroPositivo("Provisiones disponibles: ", 0)

    requeridos = calcularRecursosRequeridos(destino["diasIda"], tripulantes)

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
    """Verifica si el combustible cubre ida, regreso y reserva, y advierte cuando el margen adicional es bajo."""
    combustibleTotal = combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE
    combustibleAdicional = combustible - combustibleTotal
    suficiente = combustible >= combustibleTotal

    print(f"Combustible disponible: {combustible} unidades")
    print(f"Combustible para llegar: {combustibleIda} unidades")
    print(f"Combustible para regresar: {combustibleRegreso} unidades")
    print(f"Reserva de combustible: {RESERVA_COMBUSTIBLE} unidades")
    print(f"Combustible total requerido: {combustibleTotal} unidades")
    print(f"Combustible adicional: {combustibleAdicional} unidades")

    if suficiente:
        if combustibleAdicional < MARGEN_COMBUSTIBLE_MINIMO:
            print("Advertencia: el margen adicional de combustible es bajo.")
    elif combustible >= combustibleIda:
        print("El combustible solo alcanza para llegar al destino, no para regresar.")
    else:
        print("El combustible no alcanza ni siquiera para llegar al destino.")

    return suficiente, combustibleAdicional


def verificarRecursosTripulacion(oxigeno, oxigenoRequerido, provisiones, provisionesRequeridas):
    """Verifica si hay oxígeno y provisiones para la tripulación."""
    abastecida = oxigeno >= oxigenoRequerido and provisiones >= provisionesRequeridas

    if abastecida:
        print("La nave posee recursos suficientes para la tripulación.")
    else:
        print("La nave no posee recursos suficientes para la tripulación.")

    return abastecida


def determinarNivelRiesgo(combustibleAdicional, tripulacionAbastecida):
    """Clasifica el riesgo de la misión según el margen de combustible y el soporte de la tripulación."""
    if combustibleAdicional < 0 or not tripulacionAbastecida:
        return RIESGO_ALTO
    if combustibleAdicional < MARGEN_COMBUSTIBLE_MINIMO:
        return RIESGO_MEDIO
    return RIESGO_BAJO


def autorizarLanzamiento(mision, bitacora):
    """Evalúa todas las condiciones de lanzamiento, actualiza el estado de la misión y registra el resultado en la bitácora."""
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

    nivelRiesgo = determinarNivelRiesgo(combustibleAdicional, tripulacionAbastecida)
    print(f"Nivel de riesgo: {nivelRiesgo}")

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
    """Permite indicar si ocurre una situación durante el viaje, en qué día y cuántas unidades se pierden."""
    print("\n¿Ocurre alguna situación durante el viaje?")
    print("1. Ninguna")
    print("2. Fuga de combustible")
    print("3. Fuga de oxígeno")
    print("4. Falla de energía")
    print("5. Pérdida de provisiones")
    tipo = leerOpcion("Seleccione una opción: ", INCIDENTE_PERDIDA_PROVISIONES, "Opción no válida.")
    incidente = {"tipo": tipo, "dia": 0, "cantidad": 0}
    if tipo != INCIDENTE_NINGUNO:
        incidente["dia"] = leerOpcion(
            f"Día en que ocurre (1 a {diasViaje}): ", diasViaje, "Día fuera del rango del viaje."
        )
        incidente["cantidad"] = leerEnteroPositivo("Unidades perdidas: ", 1)

    return incidente


def simularViaje(mision, bitacora):
    """Simula el viaje día por día, verificando los recursos antes de consumirlos y vigilando el combustible de regreso."""
    incidente = seleccionarIncidente(mision["diasViaje"])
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
    diaActual = 0
    puedeContinuar = True
    regresoAdvertido = False

    print(f"\n--- Viaje hacia {mision['destino']} ---")
    while diaActual < mision["diasViaje"] and puedeContinuar:
        diaSiguiente = diaActual + 1

        if incidente["tipo"] != INCIDENTE_NINGUNO and incidente["dia"] == diaSiguiente:
            recurso = recursosIncidente[incidente["tipo"]]
            nombreRecurso = nombres[recurso]
            perdida = min(incidente["cantidad"], mision[recurso])
            mision[recurso] -= perdida
            print(
                f"¡Incidente en el día {diaSiguiente}! "
                f"Se perdieron {perdida} unidades de {nombreRecurso}."
            )
            bitacora.append(f"Incidente día {diaSiguiente}: pérdida de {perdida} de {nombreRecurso}.")

        faltantes = [recurso for recurso, consumo in consumos.items() if mision[recurso] < consumo]
        if not faltantes:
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

            combustibleNecesario = (
                (mision["diasViaje"] - diaActual) * CONSUMO_COMBUSTIBLE_DIA
                + mision["combustibleRegreso"]
            )
            if mision["combustible"] < combustibleNecesario and not regresoAdvertido:
                print("Advertencia: el combustible de regreso está comprometido.")
                bitacora.append("Advertencia: combustible de regreso comprometido.")
                regresoAdvertido = True
        else:
            puedeContinuar = False
            print(f"Viaje interrumpido en el día {diaSiguiente}.")
            for recurso in faltantes:
                print(f"Recurso insuficiente: {nombres[recurso]}")
            print(f"Días completados: {diaActual}")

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
    """Ejecuta una actividad si hay energía y provisiones suficientes."""
    realizada = (
        mision["energia"] >= actividad["energia"]
        and mision["provisiones"] >= actividad["provisiones"]
    )

    if realizada:
        mision["energia"] -= actividad["energia"]
        mision["provisiones"] -= actividad["provisiones"]
        mision["actividades"] += 1
        mision["puntos"] += actividad["puntos"]
        puntuaciones.append(actividad["puntos"])
        print(f"Actividad realizada: {actividad['nombre']}. Puntos obtenidos: {actividad['puntos']}")
        bitacora.append(f"{actividad['nombre']} realizada (+{actividad['puntos']} puntos).")
    else:
        print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")

    return realizada


def ejecutarExploracion(mision, puntuaciones, bitacora):
    """Presenta el menú de actividades mientras se cumplan las tres condiciones de permanencia."""
    actividadesSesion = 0
    finalizar = False
    recursosSuficientes = True

    print(f"\n--- Exploración en {mision['destino']} ---")
    while (
        not finalizar
        and recursosSuficientes
        and mision["energia"] >= ENERGIA_MINIMA_ACTIVIDAD
    ):
        print(f"\nEnergía: {mision['energia']} | Provisiones: {mision['provisiones']}")
        for indice, actividad in enumerate(ACTIVIDADES):
            print(
                f"{indice + 1}. {actividad['nombre']} (energía {actividad['energia']}, "
                f"provisiones {actividad['provisiones']}, puntos {actividad['puntos']})"
            )
        print(f"{OPCION_FINALIZAR_EXPLORACION}. Finalizar exploración")
        opcion = leerEnteroPositivo("Seleccione una actividad: ", 0)

        match opcion:
            case 1 | 2 | 3:
                indiceActividad = opcion - 1
                recursosSuficientes = realizarActividad(
                    mision, ACTIVIDADES[indiceActividad], puntuaciones, bitacora
                )
                if recursosSuficientes:
                    actividadesSesion += 1
                    if indiceActividad == INDICE_RECOLECTAR_MUESTRA:
                        mision["muestras"] += 1
                        bitacora.append("Muestra recolectada.")
            case 4:
                finalizar = True
            case _:
                print("Opción no válida.")

    if not finalizar and recursosSuficientes:
        print("No queda energía para ninguna actividad. La exploración finaliza.")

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
    """Determina si el combustible alcanza para regresar."""
    return combustible >= combustibleRegreso, combustible - combustibleRegreso


def calcularDiasSupervivencia(tripulantes, oxigeno, provisiones, energia):
    """Estima los días completos que sobrevive una tripulación varada."""
    consumoOxigeno = tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA
    consumoProvisiones = tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA
    diasOxigeno = oxigeno // consumoOxigeno
    diasProvisiones = provisiones // consumoProvisiones
    diasEnergia = energia // CONSUMO_ENERGIA_DIA

    # Menor valor sin usar min()
    diasSupervivencia = diasOxigeno
    if diasProvisiones < diasSupervivencia:
        diasSupervivencia = diasProvisiones
    if diasEnergia < diasSupervivencia:
        diasSupervivencia = diasEnergia

    criticos = []
    if diasOxigeno == diasSupervivencia:
        criticos.append("oxígeno")
    if diasProvisiones == diasSupervivencia:
        criticos.append("provisiones")
    if diasEnergia == diasSupervivencia:
        criticos.append("energía")
    recursoCritico = ", ".join(criticos)
    return diasSupervivencia, recursoCritico


def evaluarRegreso(mision, bitacora):
    """Muestra si el regreso es posible; si no, declara la tripulación varada y calcula su supervivencia."""
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"]
    )

    print("\n--- Verificación del regreso ---")
    if regresoPosible:
        mision["estado"] = ESTADO_REGRESO_POSIBLE
        print("Estado de regreso: REGRESO POSIBLE")
        print(f"Combustible disponible: {mision['combustible']} unidades")
        print(f"Combustible requerido para regresar: {mision['combustibleRegreso']} unidades")
        print(f"Combustible después del regreso: {combustibleDespues} unidades")
        bitacora.append("Combustible de regreso verificado.")
    else:
        mision["estado"] = ESTADO_VARADA
        diasSupervivencia, recursoCritico = calcularDiasSupervivencia(
            mision["tripulantes"], mision["oxigeno"], mision["provisiones"], mision["energia"]
        )
        mision["diasSupervivencia"] = diasSupervivencia
        mision["recursoCritico"] = recursoCritico
        print("Estado de regreso: REGRESO NO POSIBLE")
        print("La tripulación ha quedado varada.")
        print(
            f"Combustible disponible: {mision['combustible']} | "
            f"requerido: {mision['combustibleRegreso']}"
        )
        print(f"Días estimados de supervivencia: {diasSupervivencia}")
        if recursoCritico.count(",") > 0:
            print(f"Existen varios recursos críticos: {recursoCritico}")
        else:
            print(f"Recurso crítico: {recursoCritico}")
        bitacora.append("Combustible de regreso insuficiente.")
        bitacora.append("Tripulación varada.")
        bitacora.append(f"Supervivencia estimada: {diasSupervivencia} días.")

    return regresoPosible


# Funciones de resultados científicos (estadísticas y ordenamiento)
def calcularEstadisticas(puntuaciones):
    """Calcula cantidad, total, promedio, mayor y menor puntuación con recorridos propios (sin sum, min ni max)."""
    cantidad = len(puntuaciones)
    total = 0
    mayor = 0
    menor = 0
    promedio = 0.0

    if cantidad > 0:
        mayor = puntuaciones[0]
        menor = puntuaciones[0]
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
    """Ordena una copia de las puntuaciones con el método de burbuja."""
    ordenadas = list(puntuaciones)
    cantidad = len(ordenadas)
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
    """Submenú para ver estadísticas y ordenar las puntuaciones."""
    opcion = 0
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
    """Indica si la nave ya alcanzó el destino según su estado."""
    return mision["estado"] in (ESTADO_EN_DESTINO, ESTADO_REGRESO_POSIBLE, ESTADO_VARADA)


# Funciones de consulta: estado, bitácora y resumen final
def mostrarEstadoMision(mision):
    """Muestra el estado actual de la misión."""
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
    """Muestra los eventos de la bitácora numerados en orden."""
    print("\n--- Bitácora de la misión ---")
    if len(bitacora) == 0:
        print("La bitácora está vacía.")
    for indice in range(len(bitacora)):
        print(f"{indice + 1}. {bitacora[indice]}")


def determinarEstadoFinal(mision):
    """Determina el estado final de la misión."""
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"]
    )

    if not haLlegadoAlDestino(mision):
        estadoFinal = "Misión fallida"
    elif mision["actividades"] > 0 and regresoPosible:
        estadoFinal = "Misión exitosa"
    elif mision["actividades"] > 0:
        estadoFinal = "Misión parcialmente exitosa"
    else:
        estadoFinal = "Misión sin exploración"

    return estadoFinal


def mostrarResumenFinal(mision):
    """Muestra el resumen final con misión, recursos, exploración, regreso y estado final."""
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"]
    )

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
    if not haLlegadoAlDestino(mision):
        print("La nave no alcanzó el destino.")
    elif regresoPosible:
        print(
            f"Combustible requerido: {mision['combustibleRegreso']} | Disponible: "
            f"{mision['combustible']} | Después del regreso: {combustibleDespues}"
        )
    else:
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
    """Coordina el sistema mediante el menú principal y controla el orden de las operaciones con el estado de la misión."""
    mision = {"estado": ESTADO_SIN_PREPARAR}
    bitacora = []
    puntuaciones = []
    opcion = 0

    print("=== MISIÓN ÓRBITA - Simulador de exploración espacial ===")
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