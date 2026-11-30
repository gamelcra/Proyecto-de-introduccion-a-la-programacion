"""
Universidad de Lima - Carrera de Ingeniería de Sistemas
Curso: Introducción a la Programación (2026-2)
Trabajo Final: Sistema de Monitoreo de Asistencia de una Gira Mundial de Bandas de Música
"""

import random
import time

VERSION_SISTEMA = "GM-26.2"
MAX_BANDAS = 40
MAX_PAISES = 15
MIN_ASISTENCIA = 3000
MAX_ASISTENCIA = 90000


# ==============================================================================
# BLOQUE 1: VALIDACIÓN DE ENTRADAS Y UTILIDADES DE TEXTO
# ==============================================================================

def normalizar_texto_gm(texto):
    """Limpia espacios en los extremos, pasa a mayúsculas y quita tildes básicas."""
    inicio = 0
    fin = len(texto) - 1

    while inicio <= fin and texto[inicio] == " ":
        inicio = inicio + 1

    while fin >= inicio and texto[fin] == " ":
        fin = fin - 1

    if inicio > fin:
        return ""

    texto_limpio = texto[inicio:fin + 1].upper()
    resultado = ""

    for i in range(len(texto_limpio)):
        letra = texto_limpio[i]
        if letra == "Á":
            resultado = resultado + "A"
        elif letra == "É":
            resultado = resultado + "E"
        elif letra == "Í":
            resultado = resultado + "I"
        elif letra == "Ó":
            resultado = resultado + "O"
        elif letra == "Ú":
            resultado = resultado + "U"
        elif letra == "Ü":
            resultado = resultado + "U"
        else:
            resultado = resultado + letra

    return resultado


def leer_entero_validado_gm(mensaje, minimo, maximo):
    """Lee un número entero por consola validando formato numérico y rango permitido."""
    while True:
        entrada = input(mensaje)
        texto = normalizar_texto_gm(entrada)

        if len(texto) == 0:
            print(f"  [Error] Debe ingresar un valor entero entre {minimo} y {maximo}.")
        else:
            es_valido = True
            posicion_inicio = 0

            if texto[0] == "-":
                if len(texto) == 1:
                    es_valido = False
                else:
                    posicion_inicio = 1

            i = posicion_inicio
            while i < len(texto) and es_valido:
                if texto[i] < "0" or texto[i] > "9":
                    es_valido = False
                i = i + 1

            if not es_valido:
                print("  [Error] Entrada no válida. Ingrese solo números enteros sin letras ni decimales.")
            else:
                numero = int(texto)
                if numero < minimo or numero > maximo:
                    print(f"  [Error] El valor debe estar entre {minimo} y {maximo} (ambos incluidos).")
                else:
                    return numero


def unir_nombres_gm(lista_nombres):
    """Une los textos de una lista en una sola cadena separada por comas."""
    texto = ""
    for k in range(len(lista_nombres)):
        if texto == "":
            texto = lista_nombres[k]
        else:
            texto = texto + ", " + lista_nombres[k]
    return texto


def calcular_total_pais_gm(matriz, idx_pais):
    """Suma la asistencia de todas las bandas en un país (recorre una fila de la matriz)."""
    total = 0
    for j in range(len(matriz[idx_pais])):
        total = total + matriz[idx_pais][j]
    return total


def calcular_total_banda_gm(matriz, idx_banda):
    """Suma la asistencia de una banda en todos los países (recorre una columna de la matriz)."""
    total = 0
    for i in range(len(matriz)):
        total = total + matriz[i][idx_banda]
    return total


# ==============================================================================
# BLOQUE 2: CONFIGURACIÓN DEL ENTORNO, SIMULACIÓN Y VISUALIZACIÓN DE MATRIZ
# ==============================================================================

def configurar_entorno_gm():
    """Configura la capacidad operativa del mes y simula la matriz de asistencia."""
    paises_catalogo = [
        "Perú", "Chile", "Argentina", "Colombia", "Brasil",
        "Ecuador", "Uruguay", "Paraguay", "Bolivia", "México",
        "Estados Unidos", "España", "Francia", "Alemania", "Japón"
    ]

    print("=" * 72)
    print(f"SISTEMA DE MONITOREO DE GIRA MUNDIAL DE BANDAS - VERSIÓN {VERSION_SISTEMA}".center(72))
    print("=" * 72)
    print("Capacidades máximas operativas de la promotora:")
    print(f"  - Techo máximo de bandas en gira : {MAX_BANDAS} bandas")
    print(f"  - Techo máximo de países visitados: {MAX_PAISES} países")
    print(f"  - Rango de asistencia simulada    : {MIN_ASISTENCIA} a {MAX_ASISTENCIA} personas")
    print("-" * 72)

    num_bandas = leer_entero_validado_gm(
        f"Ingrese la cantidad exacta de bandas (1 a {MAX_BANDAS}): ",
        1,
        MAX_BANDAS
    )
    num_paises = leer_entero_validado_gm(
        f"Ingrese la cantidad exacta de países (1 a {MAX_PAISES}): ",
        1,
        MAX_PAISES
    )

    paises_habilitados = []
    for i in range(num_paises):
        paises_habilitados.append(paises_catalogo[i])

    bandas_habilitadas = []
    for j in range(num_bandas):
        bandas_habilitadas.append(f"Banda {j + 1}")

    # Estructura bidimensional: filas = países, columnas = bandas
    matriz_asistencia = []
    for i in range(num_paises):
        fila_pais = []
        for j in range(num_bandas):
            asistentes = random.randint(MIN_ASISTENCIA, MAX_ASISTENCIA)
            fila_pais.append(asistentes)
        matriz_asistencia.append(fila_pais)

    print("-" * 72)
    print(f"Simulación inicializada correctamente: {num_paises} países x {num_bandas} bandas.")
    print("Países habilitados para la gira mensual:")
    for i in range(len(paises_habilitados)):
        print(f"  {i + 1:>2}. {paises_habilitados[i]}")
    print("=" * 72)

    return [matriz_asistencia, paises_habilitados, bandas_habilitadas]


def mostrar_matriz_asistencia_gm(matriz, paises, bandas):
    """Despliega la matriz bidimensional de asistencia en bloques legibles de columnas."""
    num_paises = len(matriz)
    num_bandas = len(bandas)
    columnas_por_bloque = 6

    print("\n" + "=" * 78)
    print(f"MATRIZ DE ASISTENCIA DE LA GIRA (Filas: Países | Columnas: Bandas) [{VERSION_SISTEMA}]")
    print("=" * 78)

    inicio_col = 0
    while inicio_col < num_bandas:
        fin_col = inicio_col + columnas_por_bloque
        if fin_col > num_bandas:
            fin_col = num_bandas

        encabezado = f"{'N°':<3} {'País':<16}"
        for j in range(inicio_col, fin_col):
            encabezado = encabezado + f"{bandas[j]:>10}"
        print(encabezado)
        print("-" * len(encabezado))

        for i in range(num_paises):
            linea = f"{i + 1:<3} {paises[i]:<16}"
            for j in range(inicio_col, fin_col):
                linea = linea + f"{matriz[i][j]:>10}"
            print(linea)

        print("-" * len(encabezado))
        inicio_col = fin_col


# ==============================================================================
# BLOQUE 3: REPORTES DE CONVOCATORIA CON MANEJO DE EMPATES
# ==============================================================================

def reporte_banda_menor_total_gm(matriz, bandas):
    """Identifica la(s) banda(s) con menor asistencia total acumulada en la gira."""
    num_bandas = len(bandas)
    totales_bandas = []

    for j in range(num_bandas):
        totales_bandas.append(calcular_total_banda_gm(matriz, j))

    menor_total = totales_bandas[0]
    for j in range(1, num_bandas):
        if totales_bandas[j] < menor_total:
            menor_total = totales_bandas[j]

    bandas_empatadas = []
    for j in range(num_bandas):
        if totales_bandas[j] == menor_total:
            bandas_empatadas.append(bandas[j])

    print("\n--- 1. BANDA(S) CON MENOR ASISTENCIA TOTAL EN LA GIRA ---")
    print(f"Asistencia total mínima acumulada: {menor_total} asistentes")
    if len(bandas_empatadas) > 1:
        print(f"Se detectó un EMPATE entre {len(bandas_empatadas)} bandas:")
    else:
        print("Banda identificada:")

    for k in range(len(bandas_empatadas)):
        print(f"  * {bandas_empatadas[k]}")

    return [menor_total, bandas_empatadas]


def reporte_pais_mayor_por_banda_gm(matriz, paises, bandas):
    """Identifica el país (o países empatados) de mayor asistencia para cada banda."""
    num_paises = len(matriz)
    num_bandas = len(bandas)
    resumen = []

    print("\n--- 2. PAÍS(ES) CON MAYOR ASISTENCIA POR CADA BANDA ---")
    print(f"{'Banda':<12} {'Máx. Asistencia':>16}   {'País(es) con récord'}")
    print("-" * 68)

    for j in range(num_bandas):
        mayor_asistencia = matriz[0][j]
        for i in range(1, num_paises):
            if matriz[i][j] > mayor_asistencia:
                mayor_asistencia = matriz[i][j]

        paises_maximos = []
        for i in range(num_paises):
            if matriz[i][j] == mayor_asistencia:
                paises_maximos.append(paises[i])
        texto_paises = unir_nombres_gm(paises_maximos)

        etiqueta_empate = ""
        if len(paises_maximos) > 1:
            etiqueta_empate = " [EMPATE]"

        print(f"{bandas[j]:<12} {mayor_asistencia:>16}   {texto_paises}{etiqueta_empate}")
        resumen.append([bandas[j], mayor_asistencia, paises_maximos])

    return resumen


def reporte_banda_menor_por_pais_gm(matriz, paises, bandas):
    """Identifica la banda (o bandas empatadas) con menor asistencia en cada país."""
    num_paises = len(matriz)
    num_bandas = len(bandas)
    resumen = []

    print("\n--- 3. BANDA(S) CON MENOR ASISTENCIA EN CADA PAÍS ---")
    print(f"{'País':<16} {'Mín. Asistencia':>16}   {'Banda(s) con menor público'}")
    print("-" * 72)

    for i in range(num_paises):
        menor_asistencia = matriz[i][0]
        for j in range(1, num_bandas):
            if matriz[i][j] < menor_asistencia:
                menor_asistencia = matriz[i][j]

        bandas_minimas = []
        for j in range(num_bandas):
            if matriz[i][j] == menor_asistencia:
                bandas_minimas.append(bandas[j])
        texto_bandas = unir_nombres_gm(bandas_minimas)

        etiqueta_empate = ""
        if len(bandas_minimas) > 1:
            etiqueta_empate = " [EMPATE]"

        print(f"{paises[i]:<16} {menor_asistencia:>16}   {texto_bandas}{etiqueta_empate}")
        resumen.append([paises[i], menor_asistencia, bandas_minimas])

    return resumen


def generar_reportes_convocatoria_gm(matriz, paises, bandas):
    """Ejecuta los tres reportes obligatorios de convocatoria con manejo de empates."""
    print("\n" + "=" * 72)
    print("REPORTES DE CONVOCATORIA DE LA GIRA (CON MANEJO DE EMPATES)".center(72))
    print("=" * 72)
    r1 = reporte_banda_menor_total_gm(matriz, bandas)
    r2 = reporte_pais_mayor_por_banda_gm(matriz, paises, bandas)
    r3 = reporte_banda_menor_por_pais_gm(matriz, paises, bandas)
    return [r1, r2, r3]


# ==============================================================================
# BLOQUE 4: ALGORITMOS DE ORDENAMIENTO (INSERCIÓN, BURBUJA Y QUICKSORT)
# ==============================================================================

def ordenar_paises_insercion_gm(matriz, paises):
    """Ordena los países de menor a mayor asistencia total usando Ordenamiento por Inserción."""
    registros = []
    num_paises = len(matriz)

    for i in range(num_paises):
        total_pais = calcular_total_pais_gm(matriz, i)
        registros.append([total_pais, paises[i], i + 1])

    # Algoritmo de Ordenamiento por Inserción (menor a mayor)
    for i in range(1, len(registros)):
        clave = registros[i]
        j = i - 1
        while j >= 0 and registros[j][0] > clave[0]:
            registros[j + 1] = registros[j]
            j = j - 1
        registros[j + 1] = clave

    print("\n" + "=" * 72)
    print("RANKING DE PAÍSES POR ASISTENCIA TOTAL (MENOR A MAYOR)".center(72))
    print("Algoritmo aplicado: Ordenamiento por Inserción".center(72))
    print("=" * 72)
    print(f"{'Pos.':<6} {'País':<18} {'Asistencia Total':>18} {'Índice Orig.':>14}")
    print("-" * 72)

    for pos in range(len(registros)):
        total = registros[pos][0]
        nombre = registros[pos][1]
        indice_orig = registros[pos][2]
        print(f"{pos + 1:<6} {nombre:<18} {total:>18} {indice_orig:>14}")

    print("=" * 72)
    return registros


def ordenar_burbuja_gm(registros):
    """Ordena una lista de registros [clave, ...] de menor a mayor mediante Burbuja."""
    lista = registros[:]
    n = len(lista)

    for i in range(n - 1):
        hubo_cambio = False
        for j in range(n - 1 - i):
            if lista[j][0] > lista[j + 1][0]:
                aux = lista[j + 1]
                lista[j + 1] = lista[j]
                lista[j] = aux
                hubo_cambio = True
        if not hubo_cambio:
            break

    return lista


def ordenar_quicksort_gm(registros):
    """Ordena una lista de registros [clave, ...] de menor a mayor mediante Quicksort."""
    # Caso base
    if len(registros) <= 1:
        return registros[:]

    # Caso recursivo (divide y vencerás)
    pivote = registros[0]
    menores = []
    iguales = []
    mayores = []

    for i in range(len(registros)):
        elemento = registros[i]
        if elemento[0] < pivote[0]:
            menores.append(elemento)
        elif elemento[0] == pivote[0]:
            iguales.append(elemento)
        else:
            mayores.append(elemento)

    return ordenar_quicksort_gm(menores) + iguales + ordenar_quicksort_gm(mayores)


def mostrar_ranking_bandas_gm(matriz, bandas):
    """Ordena y muestra el ranking de bandas usando Burbuja o Quicksort con medición de tiempo."""
    num_paises = len(matriz)
    num_bandas = len(bandas)
    registros = []

    for j in range(num_bandas):
        total_banda = calcular_total_banda_gm(matriz, j)
        registros.append([total_banda, bandas[j], j + 1])

    print("\n" + "=" * 72)
    print("RANKING DE BANDAS POR ASISTENCIA TOTAL (BURBUJA / QUICKSORT)".center(72))
    print("=" * 72)
    print("Seleccione el algoritmo de ordenamiento:")
    print("  1. Ordenamiento Burbuja (con bandera hubo_cambio)")
    print("  2. Ordenamiento Quicksort (divide y vencerás)")
    metodo = leer_entero_validado_gm("Opción (1-2): ", 1, 2)

    inicio_t = time.time()
    if metodo == 1:
        ordenados = ordenar_burbuja_gm(registros)
        nombre_metodo = "Ordenamiento Burbuja"
    else:
        ordenados = ordenar_quicksort_gm(registros)
        nombre_metodo = "Ordenamiento Quicksort"
    fin_t = time.time()
    tiempo_ms = round((fin_t - inicio_t) * 1000, 4)

    print(f"\nResultado (menor a mayor) - Método: {nombre_metodo} | Tiempo: {tiempo_ms} ms")
    print(f"{'Pos.':<6} {'Banda':<14} {'Asistencia Total':>18} {'Promedio/País':>16}")
    print("-" * 60)

    for pos in range(len(ordenados)):
        total = ordenados[pos][0]
        nombre = ordenados[pos][1]
        promedio = round(total / num_paises, 2)
        print(f"{pos + 1:<6} {nombre:<14} {total:>18} {promedio:>16.2f}")

    return ordenados


# ==============================================================================
# BLOQUE 5: ALGORITMOS DE BÚSQUEDA (BÚSQUEDA LINEAL Y BÚSQUEDA BINARIA)
# ==============================================================================

def buscar_pais_lineal_gm(paises, nombre_buscado):
    """Aplica búsqueda lineal sobre la lista de países y retorna su índice o -1."""
    objetivo = normalizar_texto_gm(nombre_buscado)

    for i in range(len(paises)):
        if normalizar_texto_gm(paises[i]) == objetivo:
            return i

    return -1


def consultar_asistencia_lineal_gm(matriz, paises, bandas):
    """Consulta la asistencia de una banda en un país usando búsqueda lineal."""
    print("\n" + "=" * 72)
    print("CONSULTA DE ASISTENCIA POR PAÍS Y BANDA (BÚSQUEDA LINEAL)".center(72))
    print("=" * 72)
    print("Países habilitados:")
    print("  " + unir_nombres_gm(paises))

    nombre_pais = input("\nIngrese el nombre del país a consultar: ")
    num_banda = leer_entero_validado_gm(
        f"Ingrese el número de la banda (1 a {len(bandas)}): ",
        1,
        len(bandas)
    )

    indice_pais = buscar_pais_lineal_gm(paises, nombre_pais)

    if indice_pais == -1:
        print(f"\n[Aviso] El país '{nombre_pais}' no corresponde a ninguno de los {len(paises)} países habilitados.")
        return -1

    indice_banda = num_banda - 1
    asistencia = matriz[indice_pais][indice_banda]

    total_pais = calcular_total_pais_gm(matriz, indice_pais)
    porcentaje = round((asistencia / total_pais) * 100, 2)

    print("\nResultado de la consulta (Búsqueda Lineal):")
    print(f"  - País encontrado       : {paises[indice_pais]} (Fila {indice_pais})")
    print(f"  - Banda seleccionada    : {bandas[indice_banda]} (Columna {indice_banda})")
    print(f"  - Asistencia registrada : {asistencia} asistentes")
    print(f"  - Participación en país : {porcentaje:.2f}% del total mensual del país")

    return asistencia


def buscar_pais_binaria_gm(registros_ordenados, nombre_buscado):
    """Aplica búsqueda binaria sobre una lista de países ordenada alfabéticamente."""
    objetivo = normalizar_texto_gm(nombre_buscado)
    izq = 0
    der = len(registros_ordenados) - 1

    while izq <= der:
        medio = (izq + der) // 2
        actual = registros_ordenados[medio][0]

        if actual == objetivo:
            return registros_ordenados[medio][2]
        elif objetivo < actual:
            der = medio - 1
        else:
            izq = medio + 1

    return -1


def consultar_asistencia_binaria_gm(matriz, paises, bandas):
    """Ordena los países alfabéticamente con Quicksort y consulta mediante búsqueda binaria."""
    print("\n" + "=" * 72)
    print("CONSULTA DE RESUMEN DE PAÍS (BÚSQUEDA BINARIA EN LISTA ORDENADA)".center(72))
    print("=" * 72)

    # Prepara lista de registros [clave_normalizada, nombre_original, indice_original]
    paises_para_ordenar = []
    for i in range(len(paises)):
        paises_para_ordenar.append([normalizar_texto_gm(paises[i]), paises[i], i])

    # Ordena previamente usando Quicksort propio antes de la búsqueda binaria
    paises_ordenados = ordenar_quicksort_gm(paises_para_ordenar)

    print("Países disponibles (ordenados alfabéticamente para búsqueda binaria):")
    nombres_ordenados = []
    for i in range(len(paises_ordenados)):
        nombres_ordenados.append(paises_ordenados[i][1])
    print("  " + unir_nombres_gm(nombres_ordenados))

    nombre_pais = input("\nIngrese el nombre del país a buscar: ")
    indice_original = buscar_pais_binaria_gm(paises_ordenados, nombre_pais)

    if indice_original == -1:
        print(f"\n[Aviso] El país '{nombre_pais}' no fue encontrado en la gira habilitada.")
        return -1

    total_pais = calcular_total_pais_gm(matriz, indice_original)
    mayor_val = matriz[indice_original][0]
    menor_val = matriz[indice_original][0]

    for j in range(len(bandas)):
        valor = matriz[indice_original][j]
        if valor > mayor_val:
            mayor_val = valor
        if valor < menor_val:
            menor_val = valor

    promedio = round(total_pais / len(bandas), 2)

    print("\nResultado de la consulta (Búsqueda Binaria):")
    print(f"  - País encontrado       : {paises[indice_original]} (Fila original {indice_original})")
    print(f"  - Total de asistentes   : {total_pais}")
    print(f"  - Promedio por banda    : {promedio:.2f}")
    print(f"  - Mayor concierto       : {mayor_val} asistentes")
    print(f"  - Menor concierto       : {menor_val} asistentes")

    return indice_original


# ==============================================================================
# BLOQUE 6: REPROGRAMACIÓN DE FECHAS (INTERCAMBIO DE VALORES)
# ==============================================================================

def reprogramar_fechas_gm(matriz, paises, bandas):
    """Intercambia las asistencias de una misma banda entre dos países sin pérdida de datos."""
    num_paises = len(matriz)
    num_bandas = len(bandas)

    print("\n" + "=" * 72)
    print("REPROGRAMACIÓN DE FECHAS DE GIRA (INTERCAMBIO DE ASISTENCIAS)".center(72))
    print("=" * 72)

    if num_paises < 2:
        print("[Aviso] Se requieren al menos 2 países habilitados para realizar un intercambio.")
        return False

    print("Índices de países habilitados:")
    for i in range(num_paises):
        print(f"  {i + 1:>2}. {paises[i]}")

    num_banda = leer_entero_validado_gm(
        f"\nIngrese el número de la banda (1 a {num_bandas}): ",
        1,
        num_bandas
    )
    pais_1 = leer_entero_validado_gm(
        f"Ingrese el número del primer país (1 a {num_paises}): ",
        1,
        num_paises
    )

    pais_2 = leer_entero_validado_gm(
        f"Ingrese el número del segundo país (1 a {num_paises}, distinto de {pais_1}): ",
        1,
        num_paises
    )
    while pais_2 == pais_1:
        print("  [Error] Debe elegir dos países distintos para reprogramar las fechas.")
        pais_2 = leer_entero_validado_gm(
            f"Ingrese el número del segundo país (1 a {num_paises}, distinto de {pais_1}): ",
            1,
            num_paises
        )

    idx_banda = num_banda - 1
    idx_p1 = pais_1 - 1
    idx_p2 = pais_2 - 1

    antes_p1 = matriz[idx_p1][idx_banda]
    antes_p2 = matriz[idx_p2][idx_banda]

    print(f"\nRegistros ANTES de la reprogramación ({bandas[idx_banda]}):")
    print(f"  - {paises[idx_p1]:<16}: {antes_p1} asistentes")
    print(f"  - {paises[idx_p2]:<16}: {antes_p2} asistentes")

    # Intercambio seguro con variable auxiliar
    aux = matriz[idx_p1][idx_banda]
    matriz[idx_p1][idx_banda] = matriz[idx_p2][idx_banda]
    matriz[idx_p2][idx_banda] = aux

    print(f"\nRegistros DESPUÉS de la reprogramación ({bandas[idx_banda]}):")
    print(f"  - {paises[idx_p1]:<16}: {matriz[idx_p1][idx_banda]} asistentes")
    print(f"  - {paises[idx_p2]:<16}: {matriz[idx_p2][idx_banda]} asistentes")
    print("\n[OK] Reprogramación completada sin pérdida ni duplicación de datos.")

    return True


# ==============================================================================
# BLOQUE 7: COMPONENTE DE INNOVACIÓN ALGORÍTMICA (RECURSIVIDAD)
# ==============================================================================

def sumar_asistencia_banda_rec_gm(matriz, idx_pais, idx_banda):
    """Suma recursivamente la asistencia total de una banda a lo largo de los países."""
    # Caso base: ya se recorrieron todos los países
    if idx_pais == len(matriz):
        return 0
    # Caso recursivo: asistencia del país actual + suma del resto de países
    else:
        return matriz[idx_pais][idx_banda] + sumar_asistencia_banda_rec_gm(
            matriz, idx_pais + 1, idx_banda
        )


def contar_estadios_banda_rec_gm(matriz, idx_pais, idx_banda, meta_estadio):
    """Cuenta recursivamente cuántos conciertos de una banda superan la meta de estadio."""
    # Caso base: no quedan más países por evaluar
    if idx_pais == len(matriz):
        return 0
    # Caso recursivo: verifica si el país actual alcanza la meta y avanza al siguiente
    else:
        cumple = 0
        if matriz[idx_pais][idx_banda] >= meta_estadio:
            cumple = 1
        return cumple + contar_estadios_banda_rec_gm(
            matriz, idx_pais + 1, idx_banda, meta_estadio
        )


def proyectar_gira_meses_rec_gm(asistencia_base, tasa_crecimiento, meses_restantes):
    """Proyecta recursivamente la asistencia acumulada en futuros meses de gira."""
    # Caso base: cero meses restantes por proyectar
    if meses_restantes == 0:
        return 0
    # Caso recursivo: suma el mes actual y proyecta el siguiente con crecimiento compuesto
    else:
        siguiente_mes = round(asistencia_base * (1 + tasa_crecimiento / 100), 2)
        return round(
            asistencia_base + proyectar_gira_meses_rec_gm(
                siguiente_mes, tasa_crecimiento, meses_restantes - 1
            ),
            2
        )


def ejecutar_auditoria_recursiva_gm(matriz, paises, bandas):
    """Módulo innovador: Auditoría logística de estadios y proyección recursiva de gira."""
    num_paises = len(paises)
    num_bandas = len(bandas)

    print("\n" + "=" * 78)
    print("INNOVACIÓN: AUDITORÍA LOGÍSTICA DE ESTADIOS Y PROYECCIÓN RECURSIVA".center(78))
    print("=" * 78)
    print("Este módulo evalúa qué bandas requieren recintos tipo Estadio (alta demanda)")
    print("y proyecta su convocatoria futura utilizando funciones recursivas.")

    meta_estadio = leer_entero_validado_gm(
        f"\nIngrese la meta mínima de público para categoría Estadio ({MIN_ASISTENCIA} a {MAX_ASISTENCIA}): ",
        MIN_ASISTENCIA,
        MAX_ASISTENCIA
    )
    meses_proyeccion = leer_entero_validado_gm(
        "Ingrese la cantidad de meses futuros a proyectar (1 a 12): ",
        1,
        12
    )
    tasa_crecimiento = leer_entero_validado_gm(
        "Ingrese la tasa de crecimiento mensual estimada en % (0 a 30): ",
        0,
        30
    )

    resultados = []
    for j in range(num_bandas):
        total_rec = sumar_asistencia_banda_rec_gm(matriz, 0, j)
        estadios_rec = contar_estadios_banda_rec_gm(matriz, 0, j, meta_estadio)
        proyeccion_rec = proyectar_gira_meses_rec_gm(total_rec, tasa_crecimiento, meses_proyeccion)

        proporcion = estadios_rec / num_paises
        if proporcion >= 0.6:
            categoria = "Gira de Estadios"
        elif proporcion >= 0.3:
            categoria = "Gira Mixta"
        else:
            categoria = "Gira de Arenas"

        # Se guarda con clave de ordenamiento = total_rec para ordenar con Quicksort
        resultados.append([total_rec, bandas[j], estadios_rec, categoria, proyeccion_rec])

    # Ordena de menor a mayor con Quicksort propio y se muestra en orden descendente (Top)
    ordenados_asc = ordenar_quicksort_gm(resultados)
    ordenados_desc = ordenados_asc[::-1]

    print(f"\nResumen Logístico (Meta Estadio >= {meta_estadio} | Proyección: {meses_proyeccion} meses al +{tasa_crecimiento}%/mes)")
    print(f"{'Banda':<10} {'Total Actual':>14} {'Estadios':>11} {'Clasificación':<18} {'Proyección Acum.':>18}")
    print("-" * 78)

    for i in range(len(ordenados_desc)):
        total_act = ordenados_desc[i][0]
        nombre_b = ordenados_desc[i][1]
        estadios = ordenados_desc[i][2]
        cat = ordenados_desc[i][3]
        proy = ordenados_desc[i][4]
        ratio_txt = f"{estadios}/{num_paises}"
        print(f"{nombre_b:<10} {total_act:>14} {ratio_txt:>11} {cat:<18} {proy:>18.2f}")

    print("-" * 78)
    print(f"Líder proyectado: {ordenados_desc[0][1]} con {ordenados_desc[0][4]:.2f} asistentes acumulados.")
    return ordenados_desc


# ==============================================================================
# BLOQUE 8: INTERFAZ DE MENÚ Y PROGRAMA PRINCIPAL
# ==============================================================================

def mostrar_menu_gm(num_paises, num_bandas):
    """Muestra las opciones interactivas numeradas del sistema."""
    print("\n" + "=" * 72)
    print(f"MENÚ PRINCIPAL - SISTEMA DE GIRA MUNDIAL [{VERSION_SISTEMA}]".center(72))
    print(f"Configuración activa: {num_paises} países | {num_bandas} bandas".center(72))
    print("=" * 72)
    print("  1. Mostrar matriz completa de asistencia (países x bandas)")
    print("  2. Reportes de convocatoria (menor total, mayor/banda, menor/país y empates)")
    print("  3. Ranking de países por asistencia total (Ordenamiento por Inserción)")
    print("  4. Ranking de bandas por asistencia total (Burbuja / Quicksort)")
    print("  5. Consultar asistencia por país y banda (Búsqueda Lineal)")
    print("  6. Consultar resumen de país en lista ordenada (Búsqueda Binaria)")
    print("  7. Reprogramar fechas de una banda (Intercambio entre dos países)")
    print("  8. Innovación: Auditoría logística de estadios y proyección (Recursividad)")
    print("  9. Reconfigurar capacidad y generar nueva simulación")
    print("  0. Salir del sistema")
    print("=" * 72)


def main_gm():
    """Controlador principal del sistema: inicializa el entorno y gestiona el menú."""
    datos = configurar_entorno_gm()
    matriz = datos[0]
    paises = datos[1]
    bandas = datos[2]

    while True:
        mostrar_menu_gm(len(paises), len(bandas))
        opcion = leer_entero_validado_gm("Seleccione una opción (0 a 9): ", 0, 9)

        if opcion == 1:
            mostrar_matriz_asistencia_gm(matriz, paises, bandas)
        elif opcion == 2:
            generar_reportes_convocatoria_gm(matriz, paises, bandas)
        elif opcion == 3:
            ordenar_paises_insercion_gm(matriz, paises)
        elif opcion == 4:
            mostrar_ranking_bandas_gm(matriz, bandas)
        elif opcion == 5:
            consultar_asistencia_lineal_gm(matriz, paises, bandas)
        elif opcion == 6:
            consultar_asistencia_binaria_gm(matriz, paises, bandas)
        elif opcion == 7:
            reprogramar_fechas_gm(matriz, paises, bandas)
        elif opcion == 8:
            ejecutar_auditoria_recursiva_gm(matriz, paises, bandas)
        elif opcion == 9:
            datos = configurar_entorno_gm()
            matriz = datos[0]
            paises = datos[1]
            bandas = datos[2]
        elif opcion == 0:
            print("\n" + "=" * 72)
            print(f"Cerrando Sistema de Monitoreo de Gira Mundial [{VERSION_SISTEMA}]. ¡Hasta pronto!")
            print("=" * 72)
            break


if __name__ == "__main__":
    main_gm()
