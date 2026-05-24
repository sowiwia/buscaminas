import random
from typing import Any
import os

# Constantes para dibujar.
BOMBA = chr(128163)  # simbolo de una mina
BANDERA = chr(127987)  # simbolo de bandera blanca
VACIO = " "  # simbolo vacio inicial

# Tipo de alias para el estado del juego
EstadoJuego = dict[str, Any]

def existe_archivo(ruta_directorio: str, nombre_archivo:str) -> bool:
    """Chequea si existe el archivo en la ruta dada"""
    return os.path.exists(os.path.join(ruta_directorio, nombre_archivo))

def colocar_minas(filas:int, columnas: int, minas:int) -> list[list[int]]:
    """
    Crea una matriz donde, dada la cantidad de filas, columnas y minas,
    se ubican las minas de manera aleatoria dentro de la matriz generada.

    Args:
        filas: Cantidad de filas del tablero.
        columnas: Cantidad de columnas del tablero.
        minas: Cantidad de minas que se deben colocar en el tablero.

    Returns:
        Una matriz con las minas colocadas aleatoriamente.
        Las minas se indican con -1 y las demás casillas con 0.
    """
    res: list[list[int]] = matriz_con_solo_elementos(0,filas, columnas)
    posiciones_minas_en_tablero: list[tuple[int,int]] = generar_lista_de_posicion_minas (res, minas)
    for indice_fila,indice_columna in posiciones_minas_en_tablero:
        res [indice_fila][indice_columna] = -1
    return res
    
def matriz_con_solo_elementos(elemento: Any, filas: int, columnas:int) -> list[list[int]]:
    """
    Crea una matriz donde, dada la cantidad de filas y columnas,
        todas las casillas de la matriz generada contienen 0.

    Args: 
        filas: Cantidad de filas del tablero. 
        columnas: Cantidad de columnas del tablero.
    
    Returns: 
        Una matriz con 0 en todas sus posiciones.                 
    """
    matriz: list[list[int]] = []
    for fila in range(filas):
        fila = [elemento] * columnas
        matriz.append(fila)
    return matriz

def lista_de_posiciones_matriz(matriz: list[list[int]]) -> list[tuple[int, int]]:
    """
    Dada una matriz, crea una lista de tuplas que contiene todas las posiciones de la matriz.

    Args:
        matriz: Matriz de entrada.

    Returns:
        Una lista de tuplas, cada tupla es una posición en matriz (posición en fila, posición en columna).

    """
    posiciones: list[tuple[int, int]] = []
    cantidad_de_filas: int = len(matriz)
    for indice_fila in range (cantidad_de_filas):
        for indice_columna in range (len(matriz[indice_fila])):
            posiciones.append((indice_fila,indice_columna))
    return posiciones

def lista_de_posiciones_con_minas(matriz: list[list[int]]) -> list[tuple[int, int]]:
    """
    Dada una matriz, crea una lista de tuplas que contiene las posiciones donde se encuentra una mina.

    Args:
        Matriz: Matriz de entrada.

    Returns:
        Una lista de tuplas que, cada tupla es una posición en matriz (posición en fila, posición en columna).
    
    """
    res: list[tuple[int, int]] = []
    for fila in range(len(matriz)):
        for columna in range(len(matriz[fila])):
            if matriz[fila][columna] == -1:
                res.append((fila, columna))
    return res

def generar_lista_de_posicion_minas (matriz: list[list[int]],minas: int) -> list [tuple[int, int]]:
    """
    Dada una matriz, crea una lista de tuplas que contiene las posiciones donde se encuentran las minas.

    Args:
        matriz: Matriz de entrada.
        minas: Cantidad de minas.

    Returns:
        Una lista de tuplas, cada tupla es una posición en matriz (posición en fila, posición en columna).

    Notes:
        La asignación de la posición de las minas se genera aleatoriamente usando random.sample.
    """
    posiciones: list[tuple[int,int]] = lista_de_posiciones_matriz (matriz)
    posicion_minas = random.sample (posiciones , minas)
    return posicion_minas

def posiciones_adyacentes_a_celda_centro (celda: tuple[int,int]) -> list[tuple[int,int]]:
    """
    Crea una lista de tuplas que contiene las posiciones de las casillas adyacentes a una celda.

    Args:
        celda: La posición de la celda.
    
    Returns:
        Una lista de tuplas, cada tupla es una posición en matriz (posición en fila, posición en columna).
    
    """
    res: list[tuple[int,int]] = []
    fila_celda: int = celda[0]
    columna_celda: int = celda[1] 
    for indice_fila in range(fila_celda - 1 ,fila_celda + 2):
        for indice_columna in range(columna_celda -1, columna_celda + 2):
            if (indice_fila, indice_columna) != celda:
                res.append((indice_fila,indice_columna))
    return res

def esta_dentro_del_tablero(posicion:tuple[int,int],tablero: list[list[int]]) -> bool:
    """
    Decide si una posición está dentro del tablero, es decir que ambos valores de la tupla que  
    representa la posición, sean positivos.

    Args:
        posicion: Posición a revisar.
        tablero: Tablero.

    Returns:
        True si posicion esta dentro del tablero, False en caso contrario.           
    """
    res: bool = False
    fila, columna = posicion
    total_filas: int = len(tablero)
    total_columnas: int = len(tablero[0])
    if fila >= 0 and fila < total_filas:
        if columna >= 0 and columna < total_columnas:
            res = True
    return res

def posiciones_adyancentes_a_celda (celda: tuple[int,int], tablero: list[list[int]]) -> list[tuple[int,int]]:
    """
    Crea una lista de tuplas que contiene las posiciones dentro del tablero que son adyacentes a la celda.

    Args:
        celda: La posición de la celda.
        tablero: Tablero.

    Returns:
        Una lista de tuplas, cada tupla es una posición en matriz (posición en fila, posición en columna).
                                              
    """
    res_aux: list[tuple[int,int]] = posiciones_adyacentes_a_celda_centro(celda)
    res: list[tuple[int,int]] = []
    for posicion in res_aux :
        if esta_dentro_del_tablero(posicion,tablero):
            res.append(posicion)
    return res

def calcular_numeros(tablero: list[list[int]]) -> None:
    """            
    Es un procedimiento que modifica el tablero pasado como parámetro de entrada para representar 
    las minas adyacentes que tiene cada posición del tablero.
    
    Args:
    tablero(se modifica): Tablero de Buscaminas.
    
    Returns:
        None
    
    """
    lista_de_posiciones: list[tuple[int,int]] = lista_de_posiciones_matriz(tablero)
    lista_de_posicion_minas_en_tablero: list[tuple[int,int]] = lista_de_posiciones_con_minas(tablero)

    for mina in lista_de_posicion_minas_en_tablero:
        posiciones_adyacentes_aux: list[tuple[int,int]] = posiciones_adyancentes_a_celda(mina,tablero)
        for indice_fila,indice_columna in lista_de_posiciones: 
            posicion_aux: tuple[int,int] = (indice_fila,indice_columna)
            if (tablero[indice_fila][indice_columna] != -1) and (posicion_aux in posiciones_adyacentes_aux):
                tablero[indice_fila][indice_columna] += 1
    return

def crear_juego(filas:int, columnas:int, minas:int) -> EstadoJuego:
    """
    Genera el estado inicial del Buscaminas y lo guarda en un diccionario.

    Args:
        filas: Cantidad de filas.
        columnas: Cantidad de columnas. 
        minas: Cantidad de minas.
    
    Returns:
        EstadoJuego : Diccionario que contiene el estado inicial del Buscaminas.
    
    """
    tablero_buscaminas: list[list[int]] = (colocar_minas(filas,columnas,minas))
    calcular_numeros(tablero_buscaminas)
    estado: EstadoJuego = {
        'filas': filas,
        'columnas': columnas,
        'minas': minas,
        'juego_terminado': False,
        'tablero': tablero_buscaminas,
        'tablero_visible': matriz_con_solo_elementos(VACIO,filas,columnas)
        }
    return estado

def obtener_estado_tablero_visible(estado: EstadoJuego) -> list[list[str]]:
    """
    Obtiene una copia de tablero_visible del diccionario EstadoJuego.

    Args:
        estado: EstadoJuego.

    Returns:
        copia de tablero_visible en EstadoJuego.
    """
    tablero_visible: list[list[str]] = estado['tablero_visible']
    res: list[list[str]] = []
    cantidad_filas: int = len(tablero_visible)
    cantidad_columnas: int = len(tablero_visible[0])
    for indice_fila in range(cantidad_filas):
        fila_aux: list[str] = []
        for indice_columna in range(cantidad_columnas):
            elemento_a_copiar: str = tablero_visible[indice_fila][indice_columna]
            fila_aux.append(elemento_a_copiar)
        res.append(fila_aux)
    return res

def marcar_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """
    En caso de que el juego no haya terminado, modifica el diccionario EstadoJuego 
    en la celda representada por (fila, columna).

    Args:
        estado(se modifica): EstadoJuego.
        fila: Fila en la que se encuentra la celda a modificar.
        columna: Columna en la que se encuentra la celda a modificar.

    Returns:
        None

    """
    celda: str = estado['tablero_visible'][fila][columna]
    if not estado['juego_terminado']:
        if celda == VACIO:
            estado['tablero_visible'][fila][columna] = BANDERA
        elif celda == BANDERA:
            estado['tablero_visible'][fila][columna] = VACIO

def descubrir_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """
    Es un procedimiento que modifica, el tablero en EstadoJuego según la celda ingresada 
    como parámetro por el usuario.

    Args:
        estado(se modifica): EstadoJuego.
        fila: Fila en la que se encuentra la celda elegida por el usuario.
        columna: Columna en la que se encuentra la celda elegida por el usuario.

    Returns:
        None

    Notes: 
        Se utiliza recursión cuando la celda elegida por el usuario tiene valor 0 y se termina
        al encontrar una posición adyacente con valor distinto de 0.
    
    """
    if estado["juego_terminado"] == True: 
        return

    adyacentes_a_posicion_de_usuario: list[tuple[int,int]] = posiciones_adyancentes_a_celda ((fila,columna),estado['tablero'])
    celda_seleccionada = estado['tablero'][fila][columna]
    celda_seleccionada_tablero_visible = estado['tablero_visible'][fila][columna]

    if celda_seleccionada_tablero_visible != VACIO:
        return
    if celda_seleccionada == -1:
        estado['tablero_visible'][fila][columna] = BOMBA
        lista_de_bombas: list[tuple[int,int]] = lista_de_posiciones_con_minas(estado['tablero'])
        mostrar_todas_las_bombas(lista_de_bombas,estado)
        estado['juego_terminado'] = True
    elif celda_seleccionada > 0:
        estado['tablero_visible'][fila][columna] = str(celda_seleccionada)        
    elif celda_seleccionada == 0:
        estado['tablero_visible'][fila][columna] = '0'
        for fila_a_pasar, columna_a_pasar in adyacentes_a_posicion_de_usuario:
            descubrir_celda(estado,fila_a_pasar,columna_a_pasar)

    if todas_celdas_seguras_descubiertas(estado['tablero'],estado['tablero_visible']):
        estado['juego_terminado'] = True
        return



def mostrar_todas_las_bombas (bombas: list[tuple[int,int]], estado: EstadoJuego) -> None:
    """
    Modifica tablero_visible en EstadoJuego para que se muestren todas las bombas en el tablero.

    Args:
        bombas: lista de posiciones de minas.
        estado(se modifica): EstadoJuego
    
    Returns:
        None

    """
    for fila_bomba,columna_bomba in bombas:
        estado['tablero_visible'][fila_bomba][columna_bomba] = BOMBA 


def verificar_victoria(estado: EstadoJuego) -> bool:
    """
    Decide si el usuario ganó el juego.

    Args:
        estado: EstadoJuego.
    
    Returns:
        True en caso de que al terminar el juego, todas las celdas sin minas
        del tablero hayan sido descubiertas en el tablero_visible. False en 
        caso contrario

    """
    tablero: list[list[int]] = estado['tablero']
    tablero_visible: list[list[str]] = estado['tablero_visible']
    res: bool = todas_celdas_seguras_descubiertas(tablero, tablero_visible)

    return res

def todas_celdas_seguras_descubiertas(tablero: list[list[int]], tablero_visible: list[list[str]]) -> bool:
    """
    Decide si las celdas sin minas del tablero están descubiertas.

    Args:
        tablero: ['tablero'] en EstadoJuego.
        tablero_visible: ['tablero_visible'] en EstadoJuego.
    
    Returns:
        True en caso de que las celdas que no están asignadas a una mina estén descubiertas. False
        en caso contrario

    """
    res: bool = True
    filas: int = len(tablero)
    columnas: int = len(tablero[0])
    
    for fila in range(filas):
        for columna in range(columnas):
            if tablero[fila][columna] != -1 and tablero_visible[fila][columna] == ' ':
                res = False
    return res

def reiniciar_juego(estado: EstadoJuego) -> None:
    """
    Modifica el estado, generando de nuevo el estado inicial del juego.

    Args:
        estado(se modifica): EstadoJuego.

    Returns:
        None
    """
    tablero_original: list[list[int]] = estado['tablero'].copy()
    estado['tablero'] = colocar_minas(estado['filas'], estado['columnas'], estado['minas'])
    tablero_nuevo: list[list[int]] = estado['tablero']
    calcular_numeros(tablero_nuevo)
    while tablero_original == tablero_nuevo:
        calcular_numeros(tablero_nuevo)
    estado['tablero_visible'] = matriz_con_solo_elementos(VACIO,estado['filas'], estado['columnas'])
    estado['juego_terminado'] = False

def guardar_estado(estado: EstadoJuego, ruta_directorio: str) -> None:
    """
    Guarda tablero y tablero_visible de estado actual en archivos de texto dentro del directorio especificado.

    Args:
        estado: EstadoJuego.
        ruta_directorio: Ruta al directorio donde se encuentrán los archivos generados.
    
    Returns:
        None

    """
    tablero: list[list[str]] = transformar_tablero_a_string(estado)
    tablero_visible: list[list[str]] = tablero_visible_cambiado(estado['tablero_visible'])
    ruta_tablero: str = os.path.join(ruta_directorio, "tablero.txt")
    ruta_tablero_visible: str = os.path.join(ruta_directorio, "tablero_visible.txt")

    archivo_tablero = open(ruta_tablero, "w", encoding="utf-8")
    for fila in tablero:
        linea: str = concatenacion_de_strings_sin_espacio(fila)
        archivo_tablero.write(linea + "\n")
    archivo_tablero.close()

    archivo_visible = open(ruta_tablero_visible, "w", encoding="utf-8")
    for fila in tablero_visible:
        linea: str = concatenacion_de_strings_sin_espacio(fila)
        archivo_visible.write(linea + "\n")
    archivo_visible.close()

def tablero_visible_cambiado(tablero_visible: list[list[str]]) -> list[list[str]]:
    """
    Genera un tablero de tipo str donde los valores de BANDERA y VACÍO cambian a "*" y "?"
    respectivamente.
    
    Args:
        tablero_visible: ['tablero_visible'] en EstadoJuego.
                         
    Returns:
        Un tablero cuyas posiciones contienen los valores "*" y "?".

    """
    res: list[list[str]] = []
    for fila in tablero_visible:
        fila_cambiada: list[str] = []
        for celda in fila:
            if celda == BANDERA:
                fila_cambiada.append("*")
            elif celda == VACIO:
                fila_cambiada.append("?")
            else:
                fila_cambiada.append(celda)
        res.append(fila_cambiada)
    return res

def transformar_tablero_a_string (estado: EstadoJuego) -> list[list[str]]:
   """
    Crea un tablero de tipo str con los valores asignados a ['tablero'] en EstadoJuego.

    Args:
        estado: EstadoJuego.

    Returns:
        Un tablero cuyas posiciones contienen valores numericos pero tipados como str.
   """
   res: list[list[str]] = []
   cantidad_filas: int = estado['filas']
   cantidad_columnas: int = estado['columnas']
   for indice_fila in range (cantidad_filas):
        res_aux: list[str] = []
        for indice_columna in range(cantidad_columnas):
            celda: int = estado['tablero'][indice_fila][indice_columna]
            res_aux.append(str(celda))
        res.append(res_aux)
   return res

def concatenacion_de_strings_sin_espacio(elementos: list[str]) -> str:
    """
    Genera un str separado únicamente por comas y sin espacios a partir de una lista de str.

    Args:
        elementos: lista de str

    Returns:
        Str con comas y sin espacios
    """
    linea: str = ""
    for elemento in range(len(elementos)):
        linea += elementos[elemento]
        if elemento < len(elementos) - 1:
            linea += ","
    return linea

def cargar_estado(estado: EstadoJuego, ruta_directorio: str) -> bool:
    """
    Determina si los archivos "tablero.txt" y "tablero_visible.txt" son validos,
    en caso de serlo, se modifica EstadoJuego.

    Args:
        estado(se modifica): EstadoJuego.
        ruta_directorio: Ruta al directorio donde se encuentran los archivos generados.

    Returns:
        True si los archivos "tablero.txt" y "tablero_visible.txt" cumplen con todas las
        condiciones del buscaminas. False en caso contrario.
        
    """

    if not (existe_archivo(ruta_directorio, "tablero.txt") and existe_archivo(ruta_directorio, "tablero_visible.txt")):
        return False
    
    ruta_tablero: str = os.path.join(ruta_directorio, "tablero.txt")
    ruta_tablero_visible: str = os.path.join(ruta_directorio,"tablero_visible.txt")
    
    archivo_tablero = open(ruta_tablero, "r", encoding="utf-8")
    lineas_tablero: list[str] = archivo_tablero.readlines()
    archivo_tablero.close()

    archivo_tablero_visible = open(ruta_tablero_visible, "r", encoding="utf-8")
    lineas_tablero_visible: list[str] = archivo_tablero_visible.readlines()
    archivo_tablero_visible.close()
    
    cantidad_de_lineas_tablero: int = len(lineas_tablero)
    canitdad_de_lineas_tablero_visible: int = len(lineas_tablero_visible)

    # condiciones que deben cumplir los archivos txt

    if not cantidad_de_lineas_tablero == canitdad_de_lineas_tablero_visible:
        return False
    
    contenido_tablero_valido: list[str] = ["-","0","1","2","3","4","5","6","7","8","\n",","]
    contenido_tablero_visible_valido: list[str] = ["*","?","0","1","2","3","4","5","6","7","8","\n",","]

    if not (contenido_valido(lineas_tablero,contenido_tablero_valido) and contenido_valido(lineas_tablero_visible,contenido_tablero_visible_valido)):
        return False 

    if contar_comas(lineas_tablero) != contar_comas(lineas_tablero_visible):
        return False
    
    if hay_comas_consecutivas(lineas_tablero) or hay_comas_consecutivas(lineas_tablero_visible):
        return False
   
    if not esta_bien_calculado_tablero(lineas_tablero):
        return False
    
    if not hay_mismo_contenido_en_tableros(lineas_tablero,lineas_tablero_visible):
        return False

    tablero: list[list[int]] = tablero_txt_a_matriz(lineas_tablero)
    tablero_visible: list[list[str]] = tablero_visible_txt_a_matriz(lineas_tablero_visible)
    
    ## Actualizo estado con cualquier contenido a un estado valido si cumple las condiciones anteriores.

    estado['filas'] = len(tablero)
    estado['columnas'] = len(tablero[0])
    estado['minas'] = len(lista_de_posiciones_con_minas(tablero))
    estado['juego_terminado'] = False
    estado['tablero'] = tablero
    estado['tablero_visible'] = tablero_visible
    
    return True

def contenido_valido (lineas : list[str], caracteres_validos: list[str]) -> bool:
    """
    Decide si las lineas contienen unicamente caracteres validos para tableros de EstadoJuego.

    Args:
        lineas : linea de texto.
        caracteres_validos: Lista de str's que contienen los caracteres validos.

    Returns:
        True si todos sus caracteres son validos. False en caso contrario.
    """
   
    for linea in lineas:
        for caracter in linea:
            if caracter not in caracteres_validos:
                return False
    return True
           
def contar_comas (lineas: list[str]) -> int:
    """
    Cantidad de comas que hay en lineas de texto.

    Args:
        lineas: lineas de texto.

    Returns:
        cantidad de comas.
    """
    contador_de_comas: int = 0
    for linea in lineas:
        for caracter in linea:
            if caracter == ",":
                contador_de_comas += 1
 
    return contador_de_comas

def hay_comas_consecutivas (lineas_archivo : list[str]) -> bool:
    """
    Decide si hay comas consecutivas en lineas de texto.

    Args:
        lineas_archivo : lineas de texto.

    Returns:
        True en caso de comas consecutivas. False en caso contrario.
    """

    for linea in lineas_archivo:
        for indice in range(len(linea) - 1):
            if (linea[indice] == ",") and (linea[indice + 1] == ","):
                return True
    return False

def tablero_a_matriz(lineas: list[str]) -> list[list[str]]:
    """
    Crea una matriz que conserva los valores y posiciones de los caracteres de lineas de texto.

    Args:
        lineas: lineas de texto.
    
    Returns:
        una matriz.
        
    """
    matriz: list[list[str]] = []

    for linea in lineas:
        fila: list[int] = []
        celda: str = ""

        for caracter in linea:
            if caracter == "," or caracter == "\n":
                fila.append(celda)
                celda = ""
            else:
                celda += caracter

        if celda != "":
            fila.append(celda)

        matriz.append(fila)

    return matriz

def esta_bien_calculado_tablero(lineas_tablero: list[str]) -> bool:
    """
    Crea una matriz con el contenido de lineas_tablero, y verifica si las posiciones adyacentes a una mina tengan sus numeros bien calculados.

    Args:
        lineas: lineas de texto.
    
    Returns:
        True: Si están bien calculados.
        False: Si existe un solo elemento de la matriz que no este bien calculado.
        
    """
    tablero_string: list[list[str]] = tablero_a_matriz(lineas_tablero)
    tablero: list[list[int]] = []    
    cantidad_filas: int = len(tablero_string)
    cantidad_columnas: int = len(tablero_string[0])
    res: bool = True
    
    ## Creo una matriz llamada tablero donde cualquier caracter que no sea menos lo reemplazo por cero.
    for indice_fila in range(cantidad_filas):
        fila_matriz_aux: list[int] = []
        for indice_columna in range(cantidad_columnas):
            caracter: str = tablero_string[indice_fila][indice_columna]
            if caracter != "-1":
                fila_matriz_aux.append(0)
            else:
                fila_matriz_aux.append(-1)
        
        tablero.append(fila_matriz_aux)

    calcular_numeros(tablero)

    ## Comparo el tablero, creado y modificado por calcular numeros (el cual sería el correcto) con el tablero que se quiere cargar en Estado.
    for indice_fila in range(cantidad_filas):
        for indice_columna in range(cantidad_columnas):
            caracter: str = tablero_string[indice_fila][indice_columna]
            entero: int = tablero[indice_fila][indice_columna]
            if not (entero == int(caracter)):
                return False

    return res

def hay_mismo_contenido_en_tableros(lineas_tablero: list[str], lineas_tablero_visible: list[str])-> bool:
    """
    Crea dos matrices que tienen el contenido de lineas_tablero y lineas_tablero_visible, 
    y verifica si en cada posición de la primera matriz tiene el contenido esperado en la misma posición
    de la segunda Matriz.

    Args:
        lineas_tablero: Lineas de archivo correspondientes a tablero
        lineas_tablero_visible: Lineas de archivo correspondientes a tablero_visible.
    
    Returns:
        True: Si todas las posiciones tienen su contenido valido correspondiente.
        False: Si existe una posición en la primera matriz cuyo contenido en tablero_visible no es valido y viceversa.
        
    """   
    tablero: list[list[str]] = tablero_a_matriz(lineas_tablero)
    tablero_visible: list[list[str]] = tablero_a_matriz(lineas_tablero_visible)
    cantidad_filas: int = len(tablero)
    cantidad_columnas: int = len(tablero[0])
    caracteres_no_enteros: list[str] = ["?","*"]

    for indice_fila in range(cantidad_filas):
        for indice_columna in range(cantidad_columnas):
            caracter_tablero_visible: str = tablero_visible[indice_fila][indice_columna]
            caracter_tablero: str = tablero[indice_fila][indice_columna]

            if caracter_tablero_visible in caracteres_no_enteros:
                continue
            if caracter_tablero == '-1' and (caracter_tablero_visible not in caracteres_no_enteros):
                return False
            if caracter_tablero_visible != caracter_tablero:
                return False
    
    return True

def tablero_txt_a_matriz (lineas_tablero: list[str]) -> list[list[int]]:
    """
    Transforma las lineas del archivo en una matriz valida para cargar en Estado

    Args:
        lineas_tablero: Lineas de archivo correspondientes a tablero
    
    Returns:
        Matriz de enteros
    """   
    tablero_string: list[str] = tablero_a_matriz(lineas_tablero)
    cantidad_filas: int = len(tablero_string)
    cantidad_columnas: int = len(tablero_string[0])
    res: list[list[int]] = []

    for indice_fila in range(cantidad_filas):
        fila_matriz_aux: list[int] = []
        for indice_columna in range(cantidad_columnas):
            caracter: str = tablero_string[indice_fila][indice_columna]
            fila_matriz_aux.append(int(caracter))
        res.append(fila_matriz_aux)
    
    return res

def tablero_visible_txt_a_matriz(lineas_tablero_visible: list[str]) -> list[list[str]]:
    """
    Transforma las lineas del archivo en una matriz valida para cargar en Estado

    Args:
        lineas_tablero_visible: Lineas de archivo correspondientes a tablero visible.
    
    Returns:
        Matriz de str's
    """   
    tablero_visible: list[list[str]] = tablero_a_matriz(lineas_tablero_visible)
    cantidad_filas: int = len(tablero_visible)
    cantidad_columnas: int = len(tablero_visible[0])
    res: list[list[str]] = []

    for indice_fila in range(cantidad_filas):
        fila_matriz_aux: list[int] = []
        for indice_columna in range(cantidad_columnas):
            caracter: str = tablero_visible[indice_fila][indice_columna]
            if caracter == "?":
                fila_matriz_aux.append(VACIO)
            elif caracter == "*":
                fila_matriz_aux.append(BANDERA)
            else:
                fila_matriz_aux.append(caracter)
        res.append(fila_matriz_aux)

    return res