import os
import unittest
from buscaminas import (crear_juego, descubrir_celda, marcar_celda, obtener_estado_tablero_visible,
                               reiniciar_juego, colocar_minas, calcular_numeros, verificar_victoria, guardar_estado, cargar_estado,lista_de_posiciones_con_minas, todas_celdas_seguras_descubiertas, BOMBA, BANDERA, VACIO, EstadoJuego)


def cant_minas_en_tablero(tablero: list[list[int]]) -> int:
    """Chequea que el número de minas en el tablero sea igual al número de minas esperado"""
    contador_minas:int = 0
    for fila in tablero:
        for celda in fila:
            if celda == -1:
                contador_minas += 1
    return contador_minas

def son_solo_ceros_y_bombas (tablero: list[list[int]]) -> bool:
    for fila in tablero:
        for celda in fila:
            if celda not in [0, -1]:
                return False
    return True

def n_cantidad_comas(lineas: list[str], n: int) -> bool:
    for linea in lineas:
        cantidad_comas = 0
        for caracter in linea:
            if caracter == ",":
                cantidad_comas += 1
        if cantidad_comas != n:
            return False
    return True

def ninguna_linea_con_espacios(lineas: list[str]) -> bool:
    for linea in lineas:
        for caracter in linea:
            if caracter == " ":
                return False
    return True

def todos_son_vacios(tablero: list[list[int]]) -> bool:
    for fila in tablero:
        for celda in fila:
            if celda != VACIO:
                return False
    return True

# 1) -------------------------------------------------------

class colocar_minasTest(unittest.TestCase):
    def test_caso_base(self):
        tablero: list[list[int]] = colocar_minas(1,2,1)
        ## Testeamos que la cantidad de minas sea la indicada
        self.assertEqual (cant_minas_en_tablero(tablero), 1)
        ## Testeamos que solo haya ceros y -1 en el tablero
        self.assertTrue(son_solo_ceros_y_bombas(tablero))

    def test_matriz_cuadrada(self):
        tablero: list[list[int]] = colocar_minas (5,5,3)
        ## Testeamos que la cantidad de minas sea la indicada
        self.assertEqual (cant_minas_en_tablero(tablero), 3)
        ## Testeamos que solo haya ceros y -1 en el tablero
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
    
    def test_matriz_grande_cuadrada(self):
        tablero: list[list[int]] = colocar_minas (25,20,34)
        ## Testeamos que la cantidad de minas sea la indicada
        self.assertEqual (cant_minas_en_tablero(tablero), 34)
        ## Testeamos que solo haya ceros y -1 en el tablero
        self.assertTrue(son_solo_ceros_y_bombas(tablero))

    def test_matriz_solo_minas(self):
        tablero: list[list[int]] = colocar_minas (7,7,48)
        ## Testeamos que la cantidad de minas sea la indicada
        self.assertEqual (cant_minas_en_tablero(tablero), 48)
        ## Testeamos que solo haya ceros y -1 en el tablero
        self.assertTrue(son_solo_ceros_y_bombas(tablero))

    def test_caso_una_columna_extremo(self):
        tablero: list[list[int]] = colocar_minas(100,1,99)
        ## Testeamos que la cantidad de minas sea la indicada
        self.assertEqual (cant_minas_en_tablero(tablero),99)
        ## Testeamos que solo haya ceros y -1 en el tablero
        self.assertTrue(son_solo_ceros_y_bombas(tablero))

    def test_caso_una_fila_extremo(self):
        tablero: list[list[int]] = colocar_minas(1,100,99)
        ## Testeamos que la cantidad de minas sea la indicada
        self.assertEqual (cant_minas_en_tablero(tablero),99)
        ## Testeamos que solo haya ceros y -1 en el tablero
        self.assertTrue(son_solo_ceros_y_bombas(tablero))

# 2) -------------------------------------------------------

class calcular_numerosTest(unittest.TestCase):
    def test_caso_mas_chico_con_una_mina(self):
        tablero = [[0,-1]]
        calcular_numeros(tablero)
        # Testeamos que el tablero tenga los números correctos
        self.assertEqual(tablero, [[1,-1]])

    def test_caso_mas_chico_matriz_columna(self):
        tablero = [[0],
                   [-1]]
        calcular_numeros(tablero)
        # Testeamos que el tablero tenga los números correctos
        self.assertEqual(tablero, [[1],
                                   [-1]])

    def test_matriz_cuadrada(self):
        tablero = [[0,-1,-1,0],
                   [0, 0,-1,0],
                   [0,0,0, -1]]
        calcular_numeros(tablero)
        self.assertEqual(tablero,[[1, -1, -1, 2],
                                  [1, 3, -1, 3],
                                  [0, 1, 2, -1]])
    def test_sin_minas(self):
        tablero = [[0,0,0],
                   [0,0,0],
                   [0,0,0]]
        calcular_numeros(tablero)
        self.assertEqual(tablero,[[0,0,0],
                                  [0,0,0],
                                  [0,0,0]])
        
    def test_matriz_grande(self):
        tablero = [[-1, 0, 0,-1, 0, 0],
                   [0, 0, 0, 0, 0, -1],
                   [-1, -1, 0, 0, 0,0],
                   [-1, 0, 0, 0, 0, 0],
                   [0, 0, 0, -1,-1, 0]]
        calcular_numeros(tablero)
        self.assertEqual(tablero,[[-1, 1, 1, -1, 2, 1],
                                  [3, 3, 2, 1, 2, -1],
                                  [-1, -1, 1, 0, 1, 1],
                                  [-1, 3, 2, 2, 2, 1],
                                  [1, 1, 1, -1,-1, 1]])
        
    def test_caso_mas_chico(self):
        tablero = [[0]]
        # Testeamos que no cambie el tablero
        calcular_numeros(tablero)
        self.assertEqual(tablero,[[0]])

    def test_caso_una_fila(self):
        tablero = [[0,0,-1,0,0]]
        calcular_numeros(tablero)
        # Testeamos que el tablero tenga los números correctos
        self.assertEqual(tablero,[[0,1,-1,1,0]])

# 3) -------------------------------------------------------

class crear_juegoTest(unittest.TestCase):
    def test_crea_juego_correctamente(self):
        estado: EstadoJuego = crear_juego(3,3,2)
        ## Testeo que filas, columnas y minas se mantegan
        self.assertEqual(estado['filas'],3)
        self.assertEqual(estado['columnas'],3)
        self.assertEqual(estado['minas'],2)
        self.assertEqual(estado['juego_terminado'],False)
        self.assertTrue(todos_son_vacios(estado['tablero_visible']))
        # Genero lista de posiciones donde hay minas y veo que coincida con la cantidad de minas preestablecidas
        posiciones_minas: list[tuple[int,int]] = lista_de_posiciones_con_minas(estado['tablero'])
        self.assertTrue(estado['minas'],len(posiciones_minas))
    def test_matriz_enorme(self):
        estado: EstadoJuego = crear_juego(100,100,201)
        ## Testeo que filas, columnas y minas se mantegan
        self.assertEqual(estado['filas'],100)
        self.assertEqual(estado['columnas'],100)
        self.assertEqual(estado['minas'],201)
        self.assertEqual(estado['juego_terminado'],False)
        self.assertTrue(todos_son_vacios(estado['tablero_visible']))

        posiciones_minas: list[tuple[int,int]] = lista_de_posiciones_con_minas(estado['tablero'])
        self.assertTrue(estado['minas'],len(posiciones_minas))

    def test_matriz_1x1(self):
        estado: EstadoJuego = crear_juego(1,1,1)
        ## Testeo que filas, columnas y minas se mantegan
        self.assertEqual(estado['filas'],1)
        self.assertEqual(estado['columnas'],1)
        self.assertEqual(estado['minas'],1)
        self.assertEqual(estado['juego_terminado'],False)
        self.assertTrue(todos_son_vacios(estado['tablero_visible']))
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)

        posiciones_minas: list[tuple[int,int]] = lista_de_posiciones_con_minas(estado['tablero'])
        self.assertTrue(estado['minas'],len(posiciones_minas))

    def test_matriz_columna(self):
        estado: EstadoJuego = crear_juego(7,1,3)
        ## Testeo que filas, columnas y minas se mantegan
        self.assertEqual(estado['filas'],7)
        self.assertEqual(estado['columnas'],1)
        self.assertEqual(estado['minas'],3)
        self.assertEqual(estado['juego_terminado'],False)
        self.assertTrue(todos_son_vacios(estado['tablero_visible']))
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)

        posiciones_minas: list[tuple[int,int]] = lista_de_posiciones_con_minas(estado['tablero'])
        self.assertTrue(estado['minas'],len(posiciones_minas))

# 4) -------------------------------------------------------

class obtener_estado_tablero_visibleTest (unittest.TestCase):
    def test_obtiene_estado_correctamente(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 2,
            'tablero': [
                [1,-1,1],
                [2,2,1],
                [-1,1,0]
            ],
            'tablero_visible': [
                [VACIO,BANDERA,VACIO],
                [VACIO,"2","1"],
                [VACIO,"1","0"]
            ],
            'juego_terminado': False
        }
        #testo que muestre el tablero visible correctamente
        copia_estado_tablero_visible: list[list[str]] = obtener_estado_tablero_visible (estado)
        self.assertEqual(copia_estado_tablero_visible, [
                           [VACIO,BANDERA,VACIO],
                           [VACIO,"2","1"],
                           [VACIO,"1","0"]  
                         ])

    def test_juego_finalizado(self):
        estado : EstadoJuego = {
            'filas' : 4,
            'columnas' : 4,
            'minas' : 3,
            'tablero' : [
                [1,-1,2,1],
                [1,1,2,-1],
                [1,1,2,1],
                [1,-1,1,0]
            ],
            'tablero_visible' : [
                ["1",VACIO,"2","1"],
                ["1","1","2",VACIO],
                ["1","1","2","1"],
                ["1",VACIO,"1","0"]
            ],
            'juego_teminado': True
        }

        copia_estado_tablero_visible: list[list[str]] = obtener_estado_tablero_visible (estado)
        self.assertEqual(copia_estado_tablero_visible, [
                        ["1",VACIO,"2","1"],
                        ["1","1","2",VACIO],
                        ["1","1","2","1"],
                        ["1",VACIO,"1","0"]
                        ])

    def test_modificar_copia (self):
        estado: EstadoJuego = {
            'filas' : 4,
            'columnas' : 5,
            'minas' : 2,
            'tablero' : [
                [0,0,0,1,-1],
                [1,1,1,1,1],
                [1,-1,1,0,0],
                [1,1,1,0,0],
            ],
            'tablero_visible' : [
                ["0","0","0","1",BANDERA],
                ["1","1","1","1","1"],
                [VACIO,VACIO,"1","0","0"],
                [VACIO,VACIO,"1","0","0"]
            ],
            'juego_terminado' : False
        }

        copia_estado_tablero_visible: list[list[str]] = obtener_estado_tablero_visible (estado)
        self.assertEqual(copia_estado_tablero_visible, [
                        ["0","0","0","1",BANDERA],
                        ["1","1","1","1","1"],
                        [VACIO,VACIO,"1","0","0"],
                        [VACIO,VACIO,"1","0","0"]
                    ])
        
        # asigno un valor diferente a la copia y chequeo que sea distinto de estado['tablero_visible]
        copia_estado_tablero_visible = [["messi"]]
        self.assertNotEqual (copia_estado_tablero_visible , estado['tablero_visible'])

    def test_verificar_copia (self):
        estado : EstadoJuego = {
            'filas' : 3,
            'columnas' : 5,
            'minas' : 2,
            'tablero' : [
                [1,1,2,1,1],
                [1,-1,2,-1,1],
                [1,1,2,1,1]
            ],
            'tablero_visible' : [
                ["1","1","2","1","1"],
                ["1",VACIO,"2",VACIO,"1"],
                ["1","1","2","1","1"]
            ],
            'juego_terminado' : True
        }

        copia_estado_tablero_visible: list[list[str]] = obtener_estado_tablero_visible (estado)
        self.assertEqual(copia_estado_tablero_visible, [
                ["1","1","2","1","1"],
                ["1",VACIO,"2",VACIO,"1"],
                ["1","1","2","1","1"]
            ])
        
        # asigno valor diferente a estado['tablero_visible] y chequeo que sea distinto de la copia 
        estado['tablero_visible'] = [
                        ["aquarus", "pomelo"],
                        ["cocaZero" , "mostaza"]
                                    ]
        
        self.assertNotEqual (copia_estado_tablero_visible , estado['tablero_visible'])

        
# 5) -------------------------------------------------------

class marcar_celdaTest (unittest.TestCase):
    def test_marca_celda_BANDERA_a_VACIO(self):
        estado: EstadoJuego = {
            'filas': 4,
            'columnas': 4,
            'minas': 3,
            'tablero': [
                [1,-1,1,0],
                [1,2,2,1],
                [1,2,-1,1],
                [-1,2,1,1]
            ],
            'tablero_visible' : [
                [VACIO,BANDERA,"1","0"],
                [VACIO,VACIO,"2","1"],
                [BANDERA,VACIO,VACIO,VACIO],
                [VACIO,VACIO,BANDERA,VACIO]
            ],
            'juego_terminado' : False
        }
        marcar_celda (estado, 2, 0)
        # Testeamos que la celda cambie de BANDERA a VACIO
        self.assertEqual(estado['tablero_visible'], [
                [VACIO,BANDERA,"1","0"],
                [VACIO,VACIO,"2","1"],
                [VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,BANDERA,VACIO]
                ])
    def test_marca_celda_VACIO_a_BANDERA(self):
        estado: EstadoJuego = {
            'filas': 4,
            'columnas': 4,
            'minas': 3,
            'tablero': [
                [1,-1,1,0],
                [1,2,2,1],
                [1,2,-1,1],
                [-1,2,1,1]
            ],
            'tablero_visible' : [
                [VACIO,BANDERA,"1","0"],
                [VACIO,VACIO,"2","1"],
                [BANDERA,VACIO,VACIO,VACIO],
                [VACIO,VACIO,BANDERA,VACIO]
            ],
            'juego_terminado' : False
            }
        marcar_celda (estado,2,1)
        #testeamos que la celda cambie de VACIO a BANDERA
        self.assertEqual (estado['tablero_visible'],[
                [VACIO,BANDERA,"1","0"],
                [VACIO,VACIO,"2","1"],
                [BANDERA,BANDERA,VACIO,VACIO],
                [VACIO,VACIO,BANDERA,VACIO]
        ])

    def test_marcar_y_desmarcar_celda(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[0, 0], [0, 0]],
            'tablero_visible': [[VACIO, VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }
        marcar_celda(estado, 1, 1)
        self.assertEqual(estado['tablero_visible'][1][1], BANDERA)
        marcar_celda(estado, 1, 1)
        self.assertEqual(estado['tablero_visible'][1][1], VACIO)

# 6) -------------------------------------------------------

class descubrir_celdaTest(unittest.TestCase):
    def test_caso_con_todas_las_posibilidades(self):
        estado: EstadoJuego = {
            'filas': 5,
            'columnas': 5,
            'minas': 1,
            'tablero': [
                [0,0,0,0,0],
                [1,1,1,0,0],
                [1,-1,1,0,0],
                [1,1,1,0,0],
                [0,0,0,0,0]
            ],
            'tablero_visible': [
                [VACIO, BANDERA, VACIO,VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado, 3, 3)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
                [VACIO, BANDERA, '0','0', '0'],
                [VACIO, '1', '1', '0', '0'],
                [VACIO, VACIO, '1', '0', '0'],
                ['1', '1', '1', '0', '0'],
                ['0', '0', '0', '0', '0']
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 5)
        self.assertEqual(estado['columnas'], 5)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
                [0,0,0,0,0],
                [1,1,1,0,0],
                [1,-1,1,0,0],
                [1,1,1,0,0],
                [0,0,0,0,0]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        self.assertFalse(estado['juego_terminado'])
    def test_caso_con_una_mina(self):
        estado: EstadoJuego = {
            'filas': 5,
            'columnas': 5,
            'minas': 1,
            'tablero': [
                [0,0,0,0,0],
                [1,1,1,0,0],
                [1,-1,1,0,0],
                [1,1,1,0,0],
                [0,0,0,0,0]
            ],
            'tablero_visible': [
                [VACIO, BANDERA, VACIO,VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado,2,1)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['filas'], 5)
        self.assertEqual(estado['columnas'], 5)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero_visible'], [
                [VACIO, BANDERA, VACIO,VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, BOMBA, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO]
        ])
        self.assertTrue(estado['juego_terminado'])

    def test_descubrir_celda_con_numero(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [1, -1],
                [1, 1]
            ],
            'tablero_visible': [
                [VACIO, VACIO],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }

        descubrir_celda(estado, 1, 0)
        #Testeamos que descubra la celda correctamente
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            ['1', VACIO]
        ])
        self.assertEqual(estado['tablero'], [
                [1, -1],
                [1, 1]
        ])
        self.assertFalse(estado['juego_terminado'])

    def test_descubrir_celda_con_bandera(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 2,
            'tablero': [
                [1, -1, 1],
                [1, 1, 2],
                [-1,1,0]
            ],
            'tablero_visible': [
                [BANDERA, VACIO,VACIO],
                [VACIO, VACIO,VACIO],
                [BANDERA, VACIO,VACIO],
            ],
            'juego_terminado': False
        }

        descubrir_celda(estado,0,0)

        #Testeamos que no descubra la celda si tiene una bandera
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, VACIO,VACIO],
            [VACIO, VACIO,VACIO],
            [BANDERA, VACIO,VACIO],
        ])
        self.assertEqual(estado['tablero'], [
            [1, -1, 1],
            [1, 1, 2],
            [-1,1,0]
        ])
        self.assertFalse(estado['juego_terminado'])

    def test_no_hace_nada_si_juego_terminado(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [
                [0, 1, -1],
                [0, 1, 1],
                [0, 0, 0]
            ],
            'tablero_visible': [
                ['0', VACIO, BOMBA],
                ['0', '1', '1'],
                ['0', '0', '0']
            ],
            'juego_terminado': True
        }

        tablero_original = (estado['tablero_visible']).copy()

        descubrir_celda(estado,0,1)
        # Testeamos que si el juego ya terminó debe quedar igual
        self.assertEqual(estado['tablero_visible'], tablero_original)

    def test_gana_juego(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3, 
            'minas': 1,
            'tablero': [[-1,1,1],
                        [1,0,0],
                        [0,0,0]],
            'tablero_visible': [[VACIO,VACIO,'1'],
                                ['1','0','0'],
                                ['0','0','0']
            ],
            'juego_terminado': False
        }       
        descubrir_celda(estado,0,1)

        self.assertTrue(estado['juego_terminado'])
        self.assertTrue(todas_celdas_seguras_descubiertas(estado['tablero'],estado['tablero_visible']))
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], 
                                [[VACIO,'1','1'],
                                ['1','0','0'],
                                ['0','0','0']])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], 
                    [[-1,1,1],
                    [1,0,0],
                    [0,0,0]])

    def test_pierde_juego(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3, 
            'minas': 1,
            'tablero': [[-1,1,1],
                        [1,0,0],
                        [0,0,0]],
            'tablero_visible': [[VACIO,VACIO,'1'],
                                ['1','0','0'],
                                ['0','0','0']
            ],
            'juego_terminado': False
        }
              
        descubrir_celda(estado,0,0)

        self.assertTrue(estado['juego_terminado'])
        # Verifico si perdió
        self.assertFalse(todas_celdas_seguras_descubiertas(estado['tablero'],estado['tablero_visible']))
        
        # Testeamos que se descubra la celda
        self.assertEqual(estado['tablero_visible'], 
                                [[BOMBA,VACIO,'1'],
                                ['1','0','0'],
                                ['0','0','0']])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], 
                    [[-1,1,1],
                    [1,0,0],
                    [0,0,0]])
    def test_descubrir_camino_complejo_con_numeros_descubiertos_y_banderas(self):
        estado: EstadoJuego = {
            'filas': 7,
            'columnas': 9,
            'minas': 10,
            'tablero': [
                [0,0,0,0,0,0,0,1,-1],
                [0,0,0,0,1,1,2,2,2],
                [0,0,0,0,1,-1,3,-1,2],
                [1,1,2,2,2,2,-1,4,-1],
                [0,1,-1,-1,2,2,3,-1,2],
                [0,1,2,2,2,-1,2,1,1],
                [0,0,0,0,1,1,1,0,0]
            ],
            'tablero_visible': [ 
                [VACIO,BANDERA,BANDERA,BANDERA,VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,BANDERA,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,VACIO,BANDERA,'1',VACIO,'3',VACIO,'2'],
                [VACIO,BANDERA,BANDERA,'2','2','2',VACIO,'4',VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO,'2',VACIO,VACIO,'2'],
                [VACIO,VACIO,VACIO,VACIO,BANDERA,VACIO,'2',VACIO,VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO,'1',VACIO,VACIO,VACIO]
            ],
            'juego_terminado': False
        }

        descubrir_celda(estado,0,0)

        self.assertEqual(estado['tablero_visible'],
                [ 
                ['0',BANDERA,BANDERA,BANDERA,'0','0','0','1',VACIO],
                ['0',BANDERA,'0','0','1','1','2','2',VACIO],
                ['0','0','0',BANDERA,'1',VACIO,'3',VACIO,'2'],
                ['1',BANDERA,BANDERA,'2','2','2',VACIO,'4',VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO,'2',VACIO,VACIO,'2'],
                [VACIO,VACIO,VACIO,VACIO,BANDERA,VACIO,'2',VACIO,VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO,'1',VACIO,VACIO,VACIO]
                ])
        ## Testeamos que el juego no se termino
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 7)
        self.assertEqual(estado['columnas'], 9)
        self.assertEqual(estado['minas'], 10)
        self.assertEqual(estado['tablero'],
                [[0,0,0,0,0,0,0,1,-1],
                [0,0,0,0,1,1,2,2,2],
                [0,0,0,0,1,-1,3,-1,2],
                [1,1,2,2,2,2,-1,4,-1],
                [0,1,-1,-1,2,2,3,-1,2],
                [0,1,2,2,2,-1,2,1,1],
                [0,0,0,0,1,1,1,0,0]])
    def test_descubrir_camino_complejo_2(self):
        estado: EstadoJuego = {
            'filas': 7,
            'columnas': 9,
            'minas': 10,
            'tablero': [
                [0,0,0,0,0,0,0,1,-1],
                [0,0,0,0,1,1,2,2,2],
                [0,0,0,0,1,-1,3,-1,2],
                [1,1,2,2,2,2,-1,4,-1],
                [0,1,-1,-1,2,2,3,-1,2],
                [0,1,2,2,2,-1,2,1,1],
                [0,0,0,0,1,1,1,0,0]
            ],
            'tablero_visible': [ 
                [VACIO,BANDERA,BANDERA,BANDERA,VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,BANDERA,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,VACIO,BANDERA,'1',VACIO,'3',VACIO,'2'],
                [VACIO,BANDERA,BANDERA,'2','2','2',VACIO,'4',VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO,'2',VACIO,VACIO,'2'],
                [VACIO,VACIO,VACIO,VACIO,BANDERA,VACIO,'2',VACIO,VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO,'1',VACIO,VACIO,VACIO]
            ],
            'juego_terminado': False

        }

        descubrir_celda(estado,6,0)

        self.assertEqual(estado['tablero_visible'],
                [ 
                [VACIO,BANDERA,BANDERA,BANDERA,VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,BANDERA,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,VACIO,BANDERA,'1',VACIO,'3',VACIO,'2'],
                ['1',BANDERA,BANDERA,'2','2','2',VACIO,'4',VACIO],
                ['0','1',VACIO,VACIO,VACIO,'2',VACIO,VACIO,'2'],
                ['0','1','2','2',BANDERA,VACIO,'2',VACIO,VACIO],
                ['0','0','0','0','1','1',VACIO,VACIO,VACIO]
                ])               
        ## Testeamos que el juego no se termino
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 7)
        self.assertEqual(estado['columnas'], 9)
        self.assertEqual(estado['minas'], 10)
        self.assertEqual(estado['tablero'],
                [[0,0,0,0,0,0,0,1,-1],
                [0,0,0,0,1,1,2,2,2],
                [0,0,0,0,1,-1,3,-1,2],
                [1,1,2,2,2,2,-1,4,-1],
                [0,1,-1,-1,2,2,3,-1,2],
                [0,1,2,2,2,-1,2,1,1],
                [0,0,0,0,1,1,1,0,0]])


    def test_descubrir_celda_descubierta(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[0, -1], [1, 1]],
            'tablero_visible': [['0', VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        tablero_original = (estado['tablero_visible']).copy()

        descubrir_celda(estado, 0, 0)
        self.assertEqual(estado['tablero_visible'], tablero_original)

# 7) -------------------------------------------------------

class verificar_victoriaTest(unittest.TestCase):
    def test_caso_victoria(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [
                [1, -1, 1],
                [1, 1, 1],
                [0, 0, 0]
            ],
            'tablero_visible': [
                ['1', BANDERA, '1'],
                ['1', '1', '1'],
                ['0', '0', '0']
            ],
            'juego_terminado': False
        }
        # Testeamos que sea victoria cuando todas las celdas seguras fueron descubiertas 
        self.assertTrue(verificar_victoria(estado))
    def test_caso_no_victoria(self):
        estado = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [
                [1, -1, 1],
                [1, 1, 1],
                [0, 0, 0]
            ],
            'tablero_visible': [
                [VACIO, BANDERA, '1'],
                ['1', '1', '1'],
                ['0', '0', '0']
            ],
            'juego_terminado': False
        }
        # Testeamos que no sea victoria si queda al menos una celda segura sin descubrir
        self.assertFalse(verificar_victoria(estado))


# 8) -------------------------------------------------------

class reiniciar_juegoTest(unittest.TestCase):
    def test_reinicia_estado_con_minas_nuevas_y_tablero_visible_vacio(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 2,
            'tablero': [
                [-1, 1, 0],
                [1, 1, 0],
                [0, 0, 0]
            ],
            'tablero_visible': [
                [VACIO, "1", BANDERA],
                [VACIO, "1", VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': True
        }

        tablero_anterior = (estado['tablero']).copy()

        reiniciar_juego(estado)

        # Testeamos que el tablero visible tiene que estar vacío
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO, VACIO],
            [VACIO, VACIO, VACIO],
            [VACIO, VACIO, VACIO]
        ])
        # Testeamos que tenga la misma cantidad de minas, en este caso serían 2
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 2)
        # Testeamos que el estado no sea juego terminado
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que el tablero sea distinto al anterior
        self.assertNotEqual(estado['tablero'], tablero_anterior)

    def test_reinicia_despues_de_perder(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                ["*", "1"],
                ["1", "1"]
            ],
            'juego_terminado': True
        }

        tablero_anterior = (estado['tablero']).copy()

        reiniciar_juego(estado)

        # Testeamos que el tablero visible tiene que estar vacío
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            [VACIO, VACIO]
        ])
        # Testeamos que tenga la misma cantidad de minas, en este caso 1
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        # Testeamos que el estado no sea juego terminado
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que el tablero sea distinto al anterior
        self.assertNotEqual(estado['tablero'], tablero_anterior)


    def test_reinicia_despues_de_ganar(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 1,
            'minas': 1,
            'tablero': [
                [0],
                [-1],
                [1]
            ],
            'tablero_visible': [
                ["0"],
                ["*"],
                ["1"]
            ],
            'juego_terminado': True
        }

        tablero_anterior = (estado['tablero']).copy()

        reiniciar_juego(estado)

        # Testeamos que el tablero visible tiene que estar vacío
        self.assertEqual(estado['tablero_visible'], [
            [VACIO],
            [VACIO],
            [VACIO]
        ])
        # Testeamos que tenga la misma cantidad de minas, en este caso 1
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        # Testeamos que el estado no sea juego terminado
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que el tablero sea distinto al anterior
        self.assertNotEqual(estado['tablero'], tablero_anterior)


# 9) -------------------------------------------------------

class guardar_estadoTest(unittest.TestCase):
    def test_guarda_archivos_correctamente(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 3,
            'minas': 1,
            'tablero': [
                [-1, 0, 0],
                [0, 1, 0]
            ],
            'tablero_visible': [
                [BANDERA, "1", VACIO],
                ["1", "1", VACIO]
            ],
            'juego_terminado': False
        }

        carpetatest = "carpeta_test_guardar_estado/test_guarda_archivos_correctamente"
        guardar_estado(estado, carpetatest)

        ruta_tablero = os.path.join(carpetatest, "tablero.txt")
        ruta_tablero_visible = os.path.join(carpetatest, "tablero_visible.txt")

        archivo_tablero = open(ruta_tablero, "r", encoding="utf-8")
        lineas_tablero = archivo_tablero.readlines()
        archivo_tablero.close()

        archivo_visible = open(ruta_tablero_visible, "r", encoding="utf-8")
        lineas_visible = archivo_visible.readlines()
        archivo_visible.close()

        # Testeamos que tengan la misma cantidad de líneas
        self.assertEqual(len(lineas_tablero),2)
        self.assertEqual(len(lineas_visible),2)

        #Testeamos que tengan la misma cantidad de comas
        self.assertTrue(n_cantidad_comas(lineas_tablero, 2))
        self.assertTrue(n_cantidad_comas(lineas_visible, 2))

        #Testeamos que no haya espacios
        self.assertTrue(ninguna_linea_con_espacios(lineas_tablero))
        self.assertTrue(ninguna_linea_con_espacios(lineas_visible))

        # Testeamos que el contenido de "tablero_visible.txt" coincida con el mapeo de * y ? correspondientes a bandera y vacio
        self.assertEqual(lineas_tablero[0], "-1,0,0\n")
        self.assertEqual(lineas_tablero[1], "0,1,0\n")

        self.assertEqual(lineas_visible[0], "*,1,?\n")
        self.assertEqual(lineas_visible[1], "1,1,?\n")

        # Testeamos que el estado no se modifique
        self.assertEqual(estado['tablero'], [[-1, 0, 0], [0, 1, 0]])
        self.assertEqual(estado['tablero_visible'], [[BANDERA, "1", VACIO], ["1", "1", VACIO]])
        self.assertFalse(estado['juego_terminado'])

    def test_tablero_solo_minas(self):
        estado: EstadoJuego = {
            'filas': 5,
            'columnas': 5,
            'minas': 25,
            'tablero': [
                [-1, -1,-1,-1, -1],
                [-1, -1,-1,-1, -1],
                [-1, -1,-1,-1, -1],
                [-1, -1,-1,-1, -1],
                [-1, -1,-1,-1, -1],
            ],
            'tablero_visible': [
                [BANDERA, BANDERA,BANDERA, BANDERA, BANDERA],
                [VACIO, VACIO, VACIO, VACIO,VACIO],
                [BANDERA, VACIO, BANDERA, VACIO, BANDERA],
                [VACIO, VACIO, VACIO, VACIO, VACIO],
                [BANDERA, BANDERA,BANDERA, BANDERA, BANDERA]
            ],
            'juego_terminado': True
        }

        carpetatest = "carpeta_test_guardar_estado/test_solo_minas"
        guardar_estado(estado, carpetatest)

        ruta_tablero = os.path.join(carpetatest, "tablero.txt")
        ruta_tablero_visible = os.path.join(carpetatest, "tablero_visible.txt")

        archivo_tablero = open(ruta_tablero, "r", encoding="utf-8")
        lineas_tablero = archivo_tablero.readlines()
        archivo_tablero.close()

        archivo_visible = open(ruta_tablero_visible, "r", encoding="utf-8")
        lineas_visible = archivo_visible.readlines()
        archivo_visible.close()

        # Testeamos que tengan la misma cantidad de líneas
        self.assertEqual(len(lineas_tablero),5)
        self.assertEqual(len(lineas_visible),5)

        #Testeamos que tengan la misma cantidad de comas
        self.assertTrue(n_cantidad_comas(lineas_tablero, 4))
        self.assertTrue(n_cantidad_comas(lineas_visible, 4))

        #Testeamos que no haya espacios
        self.assertTrue(ninguna_linea_con_espacios(lineas_tablero))
        self.assertTrue(ninguna_linea_con_espacios(lineas_visible))

        # Testeamos que el contenido de "tablero_visible.txt" coincida con el mapeo de * y ? correspondientes a bandera y vacio
        self.assertEqual(lineas_tablero[0], "-1,-1,-1,-1,-1\n")
        self.assertEqual(lineas_tablero[1], "-1,-1,-1,-1,-1\n")
        self.assertEqual(lineas_tablero[2], "-1,-1,-1,-1,-1\n")
        self.assertEqual(lineas_tablero[3], "-1,-1,-1,-1,-1\n")
        self.assertEqual(lineas_tablero[4], "-1,-1,-1,-1,-1\n")

        self.assertEqual(lineas_visible[0], "*,*,*,*,*\n")
        self.assertEqual(lineas_visible[1], "?,?,?,?,?\n")
        self.assertEqual(lineas_visible[2], "*,?,*,?,*\n")
        self.assertEqual(lineas_visible[3], "?,?,?,?,?\n")
        self.assertEqual(lineas_visible[4], "*,*,*,*,*\n")

        # Testeamos que el estado no se modifique
        self.assertEqual(estado['tablero'][0], [-1, -1, -1, -1, -1])
        self.assertEqual(estado['tablero_visible'][2], [BANDERA, VACIO, BANDERA, VACIO, BANDERA])
        self.assertTrue(estado['juego_terminado'])

    def test_tablero_una_mina(self):
        estado: EstadoJuego = {
            'filas': 1,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [1,-1]
            ],
            'tablero_visible': [
                [VACIO,VACIO]
            ],
            'juego_terminado': False
        }

        carpetatest = "carpeta_test_guardar_estado/test_tablero_una_mina"
        guardar_estado(estado, carpetatest)

        ruta_tablero = os.path.join(carpetatest, "tablero.txt")
        ruta_tablero_visible = os.path.join(carpetatest, "tablero_visible.txt")

        archivo_tablero = open(ruta_tablero, "r", encoding="utf-8")
        lineas_tablero = archivo_tablero.readlines()
        archivo_tablero.close()

        archivo_visible = open(ruta_tablero_visible, "r", encoding="utf-8")
        lineas_visible = archivo_visible.readlines()
        archivo_visible.close()

        # Testeamos que tengan la misma cantidad de líneas
        self.assertEqual(len(lineas_tablero),1)
        self.assertEqual(len(lineas_visible),1)

        #Testeamos que tengan la misma cantidad de comas
        self.assertTrue(n_cantidad_comas(lineas_tablero, 1))
        self.assertTrue(n_cantidad_comas(lineas_visible, 1))

        #Testeamos que no haya espacios
        self.assertTrue(ninguna_linea_con_espacios(lineas_tablero))
        self.assertTrue(ninguna_linea_con_espacios(lineas_visible))

        # Testeamos que el contenido de "tablero_visible.txt" coincida con el mapeo de * y ? correspondientes a bandera y vacio
        self.assertEqual(lineas_tablero[0], "1,-1\n")
        self.assertEqual(lineas_visible[0], "?,?\n")

        # Testeamos que el estado no se modifique
        self.assertEqual(estado['tablero'], [[1,-1]])
        self.assertEqual(estado['tablero_visible'], [[VACIO,VACIO]])
        self.assertFalse(estado['juego_terminado'])

    def test_matriz_columna_y_minas_en_extremos(self):
        estado: EstadoJuego = {
            'filas': 4,
            'columnas': 1,
            'minas': 2,
            'tablero': [
                [-1],
                [1],
                [1],
                [-1]
            ],
            'tablero_visible': [
                [BANDERA],
                ["1"],
                ["1"],
                [VACIO]
            ],
            'juego_terminado': False
        }

        carpetatest = "carpeta_test_guardar_estado/test_columna_y_minas_en_extremos"
        guardar_estado(estado, carpetatest)

        ruta_tablero = os.path.join(carpetatest, "tablero.txt")
        ruta_tablero_visible = os.path.join(carpetatest, "tablero_visible.txt")

        archivo_tablero = open(ruta_tablero, "r", encoding="utf-8")
        lineas_tablero = archivo_tablero.readlines()
        archivo_tablero.close()

        archivo_visible = open(ruta_tablero_visible, "r", encoding="utf-8")
        lineas_visible = archivo_visible.readlines()
        archivo_visible.close()

        # Testeamos que tengan la misma cantidad de lineas
        self.assertEqual(len(lineas_tablero), 4)
        self.assertEqual(len(lineas_visible), 4)

        # Testeamos que tengan la misma cantidad de comas
        self.assertTrue(n_cantidad_comas(lineas_tablero, 0))
        self.assertTrue(n_cantidad_comas(lineas_visible, 0))

        # Testeamos que no haya espacios
        self.assertTrue(ninguna_linea_con_espacios(lineas_tablero))
        self.assertTrue(ninguna_linea_con_espacios(lineas_visible))

        # Testeamos que el contenido de "tablero_visible.txt" coincida con el mapeo de * y ? correspondientes a bandera y vacio
        self.assertEqual(lineas_tablero[0], "-1\n")
        self.assertEqual(lineas_tablero[1], "1\n")
        self.assertEqual(lineas_tablero[2], "1\n")
        self.assertEqual(lineas_tablero[3], "-1\n")

        self.assertEqual(lineas_visible[0], "*\n")
        self.assertEqual(lineas_visible[1], "1\n")
        self.assertEqual(lineas_visible[2], "1\n")
        self.assertEqual(lineas_visible[3], "?\n")

        # Testeamos que el estado no se modifique
        self.assertEqual(estado['tablero'], [[-1], [1], [1], [-1]])
        self.assertEqual(estado['tablero_visible'], [[BANDERA], ["1"], ["1"], [VACIO]])
        self.assertFalse(estado['juego_terminado'])

    def test_solo_numeros_juego_terminado(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 0,
            'tablero': [
                [2, -1, 2],
                [2, -1, 3],
                [1, 2, -1]
            ],
            'tablero_visible': [
                ["2", VACIO, "2"],
                ["2", VACIO, "3"],
                ["1", "2", VACIO]
            ],
            'juego_terminado': True
        }

        carpetatest = "carpeta_test_guardar_estado/test_solo_numeros"
        guardar_estado(estado, carpetatest)

        ruta_tablero = os.path.join(carpetatest, "tablero.txt")
        ruta_tablero_visible = os.path.join(carpetatest, "tablero_visible.txt")

        archivo_tablero = open(ruta_tablero, "r", encoding="utf-8")
        lineas_tablero = archivo_tablero.readlines()
        archivo_tablero.close()

        archivo_visible = open(ruta_tablero_visible, "r", encoding="utf-8")
        lineas_visible = archivo_visible.readlines()
        archivo_visible.close()

        # Testeamos que tengan la misma cantidad de líneas
        self.assertEqual(len(lineas_tablero), 3)
        self.assertEqual(len(lineas_visible), 3)

        # Testeamos que tengan la misma cantidad de comas
        self.assertTrue(n_cantidad_comas(lineas_tablero, 2))
        self.assertTrue(n_cantidad_comas(lineas_visible, 2))

        # Testeamos que no haya espacios
        self.assertTrue(ninguna_linea_con_espacios(lineas_tablero))
        self.assertTrue(ninguna_linea_con_espacios(lineas_visible))

        # Testeamos que el contenido de "tablero_visible.txt" coincida con el mapeo de * y ? correspondientes a bandera y vacio
        self.assertEqual(lineas_tablero[0], "2,-1,2\n")
        self.assertEqual(lineas_tablero[1], "2,-1,3\n")
        self.assertEqual(lineas_tablero[2], "1,2,-1\n")

        # Testeamos que el estado no se modifique
        self.assertEqual(estado['tablero'], [[2, -1, 2], [2, -1, 3],[1, 2, -1]])
        self.assertEqual(estado['tablero_visible'], [["2", VACIO, "2"], ["2", VACIO, "3"], ["1", "2", VACIO]])
        self.assertTrue(estado['juego_terminado'])

# 10) -------------------------------------------------------

class cargar_estadoTest(unittest.TestCase):
    def test_estado_basura_con_archivos_invalidos(self):
        estado: EstadoJuego = {
            'filas': 999,
            'columnas': -1,
            'minas': 9999,
            'tablero': [["esto","no","es"],
                        ["un","tablero","valido"]],
            'tablero_visible': 12345,
            'juego_terminado': "puede ser"
        }

        carpetatest = "carpeta_test_cargar_estado/test_estado_basura_con_archivos_invalidos"
        
        self.assertFalse(cargar_estado(estado, carpetatest))

        self.assertEqual(estado["filas"], 999)

    def test_tableros_iguales_en_valores_visibles(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [
                [-1, -1, 1],
                [1, 2, 1],
                [0, 0, 0]
            ],
            'tablero_visible': [
                [VACIO, VACIO, '2'],
                ['1','2','1'],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }

        carpetatest = "carpeta_test_cargar_estado/test_tableros_iguales_en_valores_visibles"
        self.assertFalse(cargar_estado(estado,carpetatest))

    def test_cantidad_de_adyancentes_a_minas_valido(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [2, 2],
                [1, -1]
            ],
            'tablero_visible': [
                [BANDERA, '2'],
                ['1','2'],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }

        carpetatest = "carpeta_test_cargar_estado/test_cantidad_de_adyancentes_a_minas_valido"
        self.assertFalse(cargar_estado(estado,carpetatest))

    def test_valido_tablero_grande(self):
        estado = {
            'filas': 8,
            'columnas': 8,
            'minas': 11,
            'tablero': [
                [1,1,1,1,2,-1,1,0],
                [-1,1,1,-1,2,2,3,2],
                [1,1,1,1,2,2,-1,-1],
                [0,0,0,0,1,-1,3,2],
                [2,2,1,0,1,1,1,0],
                [-1,-1,1,0,1,2,2,1],
                [2,2,1,0,1,-1,-1,1],
                [0,0,0,0,1,2,2,1]
            ],
            'tablero_visible': [
                [VACIO,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO,VACIO],
                [1,1,1,1,2,2,VACIO,VACIO],
                [0,0,0,0,1,VACIO,VACIO,VACIO],
                [2,2,1,0,1,1,VACIO,VACIO],
                [VACIO,VACIO,1,0,1,VACIO,VACIO,VACIO],
                [2,2,1,0,1,VACIO,VACIO,VACIO],
                [0,0,0,0,1,VACIO,VACIO,VACIO],
            ],
            'juego_terminado': False
        }
        carpetatest = "carpeta_test_cargar_estado/test_valido_tablero_grande"
        self.assertTrue(cargar_estado(estado,carpetatest))

    def test_estado_basura_con_archivos_invalidos(self):
        estado: EstadoJuego = {
            'filas': 999,
            'columnas': -1,
            'minas': 9999,
            'tablero': [["esto","no"],["es","un"],["tablero"]],
            'tablero_visible': 12345,
            'juego_terminado': "síii"
        }

        carpetatest = "carpeta_test_cargar_estado/test_basura_con_archivos_invalidos"
        
        self.assertFalse(cargar_estado(estado, carpetatest))

    def test_coma_al_inicio(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 4,
            'minas': 0,
            'tablero': [
                [",0", "0", "0"],
                [",1", "1", "0"],
                [",-1", "1", "0"]
            ],
            'tablero_visible': [
                [",VACIO", "VACIO", "VACIO"],
                [",'1'", " '1'", " '0'"],
                [",VACIO", "BANDERA", " '0'"]
            ],
            'juego_terminado': False
        }

        carpetatest = "carpeta_test_cargar_estado/test_coma_al_inicio"

        self.assertFalse(cargar_estado(estado, carpetatest))
    def test_coma_al_final(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 25,
            'minas': 0,
            'tablero': [
                [",25", "60", "23"],
                [",1", "1", "0"],
                [",-1", "1", "0"]
            ],
            'tablero_visible': [
                [BOMBA, "VACIO", "VACIO"],
                [",'1'", " '1'", " '0'"],
                [",VACIO", "BANDERA", " '0'"]
            ],
            'juego_terminado': False
        }

        ## Lineas de archivo que cumplen cantidad de comas, lineas, y contenido pero no la estructura adecuada.
        carpetatest = "carpeta_test_cargar_estado/test_coma_al_final"

        self.assertFalse(cargar_estado(estado, carpetatest))
    def test_coma_al_inicio_y_final(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 25,
            'minas': 0,
            'tablero': [
                [",25", "60", "23"],
                [",1", "1", "0"],
                [",-1", "1", "0"]
            ],
            'tablero_visible': [
                [BOMBA, "VACIO", "VACIO"],
                [",'1'", " '1'", " '0'"],
                [",VACIO", "BANDERA", "MESSI"]
            ],
            'juego_terminado': False
        }

        ## Lineas de archivo que cumplen cantidad de comas, lineas, y contenido pero no la estructura adecuada.
        carpetatest = "carpeta_test_cargar_estado/test_coma_inicio_y_final"
        self.assertFalse(cargar_estado(estado, carpetatest))

    def test_bomba_descubierta(self):
        estado: EstadoJuego = {
            'filas': 5,
            'columnas': 5,
            'minas': 3,
            'tablero': [
                [ "0",  "1",  "-1", "1",  "0"],
                [ "0",  "2",  "2",  "2",  "0"],
                [ "0",  "1",  "-1", "1",  "0"],
                [ "0",  "1",  "2",  "2",  "1"],
                [ "0",  "0",  "1",  "-1", "1"]
            ],
            'tablero_visible': [
                [ VACIO,  VACIO,  VACIO,   VACIO,   VACIO],
                [ VACIO,  '2',    '2',     '2',     VACIO],
                [ VACIO,  '1',    BOMBA,   '1',     VACIO],
                [ VACIO,  VACIO,  VACIO,   VACIO,   VACIO],
                [ VACIO,  VACIO,  VACIO,   VACIO,   VACIO]
            ],
            'juego_terminado': True
        }
        carpetatest = "carpeta_test_cargar_estado/test_bomba_descubierta"
        ## Archivos válidos en formato, pero hay una bomba descubierta, por lo cual no se puede cargar el estado porque es juego terminado
        self.assertFalse(cargar_estado(estado, carpetatest))

    def test_tablero_2x1_con_una_mina(self):
        estado = {
            'filas': 2,
            'columnas': 1,
            'minas': 1,
            'tablero': [[-1],
                        [1]],
            'tablero_visible': [[VACIO],
                                [BANDERA]],
            'juego_terminado': False
        }
        carpetatest = "carpeta_test_cargar_estado/test_tablero_2x1_con_una_mina"
        self.assertTrue(cargar_estado(estado, carpetatest))

    def test_numeros_mal_calculados(self):
        estado = {
            'filas': 3,
            'columnas': 3,
            'minas': 2,
            'tablero': [
                [-1, 1, 0], 
                [2, 1, 0],
                [-1, 0, 0]
            ],
            'tablero_visible': [
                [VACIO, VACIO, VACIO],
                ['2', '2',VACIO],
                [BANDERA,VACIO,VACIO]
            ],
            'juego_terminado': False
        }
        carpetatest = "carpeta_test_cargar_estado/test_numeros_mal_calculados"
        self.assertFalse(cargar_estado(estado, carpetatest))

    def test_no_coincide_mina(self):
        estado = {
            'filas': 3,
            'columnas': 2,
            'minas': 2,
            'tablero': [
                [-1, 1], 
                [2, 2],
                [-1, 2],
                [-1, 2]
            ],
            'tablero_visible': [
                ["0", VACIO],
                ["2", "2"],
                [BANDERA,VACIO],
                [BANDERA,VACIO]
            ],
            'juego_terminado': False
        }
        carpetatest = "carpeta_test_cargar_estado/test_no_coincide_mina"
        self.assertFalse(cargar_estado(estado, carpetatest))

    def test_no_coincide_numero_visible(self):
        estado = {
            'filas': 2,
            'columnas': 3,
            'minas': 2,
            'tablero': [
                [-1, 2,1], 
                [1, 2,-1],
            ],
            'tablero_visible': [
                [BANDERA, '2',VACIO],
                ['2', '2', VACIO], 
            ],
            'juego_terminado': False
        }
        carpetatest = "carpeta_test_cargar_estado/test_no_coincide_numero_visible"
        self.assertFalse(cargar_estado(estado, carpetatest))

    def test_comas_consecutivas(self):
        estado = {
            'filas': 2,
            'columnas': 3,
            'minas': 2,
            'tablero': [
                [1, 1,1], 
                [1,-1,1],
                [1,1,1]
            ],
            'tablero_visible': [
                [VACIO, '1',VACIO],
                ['1', BANDERA, VACIO],
                [VACIO, BANDERA, VACIO], 
            ],
            'juego_terminado': False
        }
        carpetatest = "carpeta_test_cargar_estado/test_comas_consecutivas"
        self.assertFalse(cargar_estado(estado, carpetatest))

    def test_cant_lineas_incorrectas(self):
        estado = {
            'filas': 2,
            'columnas': 3,
            'minas': 2,
            'tablero': [
                [1, 2,2], 
                [1,-1,-1],
            ],
            'tablero_visible': [
                [VACIO, '2',VACIO],
                ['1', VACIO, VACIO],
                [VACIO, BANDERA, VACIO], 
            ],
            'juego_terminado': False
        }
        carpetatest = "carpeta_test_cargar_estado/test_cant_lineas_incorrectas"
        self.assertFalse(cargar_estado(estado, carpetatest))