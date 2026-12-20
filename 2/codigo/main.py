import random

# Letras y números que puede introducir el jugador.
COLUMNAS = "ABCDEFGHIJ"
FILAS = tuple(str(numero) for numero in range(1, 11))

# Cada fila es una lista independiente. Se accede a una casilla con tablero[fila][columna].
# Símbolos del tablero: '-' sin disparar, 'O' barco, '+' agua disparada, 'X' impacto.
def crear_tablero():
    return [["-"] * 10 for _ in range(10)]

def crear_jugador():
    barcos = []
    # longitud y cantidad de barcos.
    for longitud, cantidad in ((4, 1), (3, 2), (2, 3), (1, 4)):
        for _ in range(cantidad):
            # Cada casilla del barco guarda su posición [fila, columna] y su estado.
            # Las posiciones se rellenan después, durante la colocación.
            casillas = [{"pos": [0, 0], "state": "O"} for _ in range(longitud)]
            barcos.append({"length": longitud, "coords": casillas})

    # El tablero permite consultar una casilla y la lista de barcos permite saber si están hundidos.
    return {"board": crear_tablero(), "ships": barcos}

def coord_a_pos(coord):
    # Quitar espacios y admitir minúsculas antes de comprobar el formato.
    coord = coord.strip().upper()
    if not coord or coord[0] not in COLUMNAS or coord[1:] not in FILAS:
        return None

    # La letra indica la columna y el resto de la cadena indica la fila.
    return [COLUMNAS.index(coord[0]), int(coord[1:]) - 1]

def pos_a_coord(col, row):
    return COLUMNAS[col] + str(row + 1)

def print_board(board):
    r=len(board)
    c=len(board[0])

    # Cabecera de columnas. El carácter 65 es la letra A.
    print("    ", end="")
    for i in range(c):
        print(chr(65+i), end=" ")
        if i+1 >= c:
            print()

    # Filas numeradas desde 1, con un espacio extra para alinear los números de una cifra.
    for i in range(1,r+1):
        col_index=""
        if len(str(i)) < 2:
            col_index=" "+str(i)+":"
        else:
            col_index=str(i)+":"

        print(col_index, sep="", end= " ")
        for box in range(c):
            print(board[i-1][box], end=" ")
        print()

def invalid_pos_ship(col, row, direction, ship, board):
    # Devuelve True si la posición está ocupada.
    if direction == 0:
        # Vertical: aumenta la fila y se mantiene la columna.
        start_row=row-1
        end_row=row+ship["length"]+1
        # Recortar los límites cuando el margen se sale del tablero (índices del 0 al 9).
        if start_row < 0:
            start_row = row
        if end_row > 10:
            end_row=10

        start_col=col-1
        end_col=col+2
        if start_col < 0:
            start_col = 0
        if end_col > 10:
            end_col=10

        # Basta encontrar una O dentro de este rectángulo para rechazar la posición.
        for r in range(start_row,end_row):
            for c in range(start_col,end_col):
                if board[r][c] == "O":
                    return True

    if direction == 1:
        # Horizontal: aumenta la columna y se mantiene la fila.
        start_col=col-1
        end_col=col+ship["length"]+1
        if start_col < 0:
            start_col = col
        if end_col > 10:
            end_col=10

        start_row=row-1
        end_row=row+2
        if start_row < 0:
            start_row = 0
        if end_row > 10:
            end_row=10

        for c in range(start_col,end_col):
            for r in range(start_row,end_row):
                if board[r][c] == "O":
                    return True

    return False

def pos_ship(col, row, direction, ship, board):
    # Guardamos la posición en el barco para saber a qué barco pertenece cada impacto.
    # También marcamos con O las casillas ocupadas del tablero del jugador.
    if direction == 0:
        for i in range(ship["length"]):
            r=row+i
            c=col
            board[r][c] = "O"
            ship["coords"][i]["pos"][0]=r
            ship["coords"][i]["pos"][1]=c

    if direction == 1:
        for i in range(ship["length"]):
            r=row
            c=col+i
            board[r][c] = "O"
            ship["coords"][i]["pos"][0]=r
            ship["coords"][i]["pos"][1]=c

def rnd_colocation(entity):
    # Los barcos están ordenados de mayor a menor tamaño para facilitar su colocación.
    for ship in entity["ships"]:
        # 0 indica vertical y 1 horizontal. La orientación se mantiene durante los reintentos.
        direction=random.randint(0,1)

        # Los límites del sorteo dejan espacio para el barco en la dirección elegida.
        # randint incluye ambos extremos, por eso el último índice válido es 9.
        if direction==1:
            r=random.randint(0, 9)
            c=random.randint(0, 10 - ship["length"])
            invalid=invalid_pos_ship(c, r, direction, ship, entity["board"])

            # Repetir el sorteo hasta encontrar una posición con espacio y separación.
            while invalid:
                r=random.randint(0, 9)
                c=random.randint(0, 10 - ship["length"])
                invalid=invalid_pos_ship(c, r, direction, ship, entity["board"])

            pos_ship(c, r, direction, ship, entity["board"])

        if direction==0:
            r=random.randint(0, 10 - ship["length"])
            c=random.randint(0, 9)
            invalid=invalid_pos_ship(c, r, direction, ship, entity["board"])

            while invalid:
                r=random.randint(0, 10 - ship["length"])
                c=random.randint(0, 9)
                invalid=invalid_pos_ship(c, r, direction, ship, entity["board"])

            pos_ship(c, r, direction, ship, entity["board"])

def evaluar_disparo(defensor, fila, columna):
    # Consulta el resultado antes de modificar el tablero.
    if defensor["board"][fila][columna] == "-":
        return "A", None, None

    # Buscar el barco al que pertenece esta posición.
    for barco in defensor["ships"]:
        for casilla in barco["coords"]:
            if casilla["pos"] == [fila, columna]:
                # Este disparo hunde el barco si todas sus demás casillas ya tienen una X.
                hundido = all(
                    otra["state"] == "X"
                    for otra in barco["coords"]
                    if otra is not casilla
                )
                resultado = "H" if hundido else "T"
                return resultado, barco, casilla

def registrar_disparo(defensor, fila, columna, resultado, casilla):
    # El tablero muestra el disparo y el estado del barco permite detectar cuándo se hunde.
    marca = "+" if resultado == "A" else "X"
    defensor["board"][fila][columna] = marca
    # En el agua no hay una casilla de barco que actualizar.
    if casilla is not None:
        casilla["state"] = marca
    return marca

def turno_jugador(cpu, tablero_disparos):
    # Pedir la jugada hasta que sea válida y aún no se haya disparado a esa casilla.
    while True:
        entrada = input("Introduce tu jugada (ej. A5): ")
        # Una coordenada inválida devuelve None y el jugador vuelve a intentarlo.
        posicion = coord_a_pos(entrada)
        if posicion is None:
            print("Introduce una coordenada entre A1 y J10.")
            continue

        columna, fila = posicion
        if tablero_disparos[fila][columna] == "-":
            break
        print("Ya has disparado a esa casilla.")

    # El segundo valor (el barco completo) no se utiliza en este turno.
    resultado, _, casilla = evaluar_disparo(cpu, fila, columna)
    marca = registrar_disparo(cpu, fila, columna, resultado, casilla)
    # El jugador consulta sus disparos en un tablero que solo contiene casillas exploradas.
    tablero_disparos[fila][columna] = marca
    print({"A": "Agua.", "T": "Tocado.", "H": "Hundido."}[resultado])

def descartar_perimetro(pendientes, barco):
    # Al hundirse un barco, sabemos que a su alrededor hay agua, incluso en diagonal.
    for casilla in barco["coords"]:
        fila, columna = casilla["pos"]
        for fila_vecina in range(fila - 1, fila + 2):
            for columna_vecina in range(columna - 1, columna + 2):
                vecina = (fila_vecina, columna_vecina)
                # La lista contiene solo posiciones disponibles del tablero.
                # La comprobación evita borrar coordenadas inexistentes o ya eliminadas.
                if vecina in pendientes:
                    pendientes.remove(vecina)

def turno_ordenador(jugador, pendientes, objetivos):
    # Tras un tocado, se priorizan las vecinas aún disponibles. El resto se elige al azar.
    # Si objetivos está vacía, la expresión 'or' utiliza la lista de pendientes.
    fila, columna = random.choice(objetivos or pendientes)
    print(f"Ahora tiro yo: {pos_a_coord(columna, fila)}")
    esperado, barco, casilla = evaluar_disparo(jugador, fila, columna)

    # El usuario confirma A, T o H. Comparamos su respuesta con el tablero del jugador.
    while True:
        respuesta = input("Resultado (A: agua, T: tocado, H: hundido): ").strip().upper()
        if respuesta == esperado:
            break
        print("Introduce A, T o H según el estado de esa casilla y del barco en tu tablero.")

    # Se confirma el resultado antes de actualizar el tablero y retirar el disparo.
    # Al retirar esta coordenada, el ordenador no puede volver a disparar en ella.
    pendientes.remove((fila, columna))
    registrar_disparo(jugador, fila, columna, respuesta, casilla)

    if respuesta == "T":
        # Arriba, abajo, izquierda y derecha. Solo se conservan las que siguen pendientes.
        vecinas = [(fila - 1, columna), (fila + 1, columna),
                   (fila, columna - 1), (fila, columna + 1)]
        return [vecina for vecina in vecinas if vecina in pendientes]
    if respuesta == "H":
        descartar_perimetro(pendientes, barco)

    # Después de agua o hundido se vuelve a la búsqueda aleatoria.
    return []

def flota_hundida(defensor):
    # Una O representa una parte de un barco que aún no ha recibido un impacto.
    return not any("O" in fila for fila in defensor["board"])

def jugar():
    # Cada participante tiene su propio tablero y flota. El tercer tablero anota los tiros del jugador.
    jugador = crear_jugador()
    cpu = crear_jugador()
    tablero_disparos = crear_tablero()
    rnd_colocation(jugador)
    rnd_colocation(cpu)

    # Las posiciones pendientes incluyen las 100 casillas, en orden (fila, columna).
    pendientes = [(fila, columna) for fila in range(10) for columna in range(10)]
    # Aquí se guardan las posibles posiciones del barco que acaba de recibir un impacto.
    objetivos = []

    print("¡Bienvenido a Hundir la Flota!")
    # Esta impresión del tablero rival sirve para comprobar la partida durante las pruebas.
    print("\nTablero del ordenador (para comprobar la partida)")
    print_board(cpu["board"])
    print("\nTu tablero")
    print_board(jugador["board"])
    print("\nTus disparos")
    print_board(tablero_disparos)

    # Una vuelta del bucle son dos turnos, salvo que alguien gane en el primero.
    while True:
        turno_jugador(cpu, tablero_disparos)
        print("\nTus disparos")
        print_board(tablero_disparos)
        # La victoria se comprueba antes de ceder el turno al contrario.
        if flota_hundida(cpu):
            print("¡Has ganado! Has hundido toda la flota del ordenador.")
            return

        # Se guarda lo que devuelve el turno del ordenador para usarlo en el siguiente disparo.
        objetivos = turno_ordenador(jugador, pendientes, objetivos)
        print("\nTu tablero")
        print_board(jugador["board"])
        if flota_hundida(jugador):
            print("Ha ganado el ordenador. Ha hundido toda tu flota.")
            return

# Comienza la partida al ejecutar este fichero.
jugar()
