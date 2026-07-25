from src.modelos.mazo import Mazo
from src.modelos.reglas import Reglas

class Ronda:
    def __init__(self, jugador1, jugador2, mano_inicial: int, tanteador):
        self.jugadores = [jugador1, jugador2]
        self.mano_inicial = mano_inicial
        self.tanteador = tanteador

        self.mazo = Mazo()
        self.mesa = []                     # cartas jugadas en la baza actual
        self.bazas_ganadas = {j1.nombre: 0 for j1 in self.jugadores}
        self.ganador_baza_anterior = None
        self.baza_numero = 0

        # Apuestas
        self.apuesta_truco = 1
        self.truco_cantado = False
        self.envido_cantado = False
        self.flor_cantada = False
        self.finalizada = False

        # Resultados
        self.ganador_envido = None
        self.puntos_envido = 0
        self.ganador_truco = None
        self.puntos_truco = 0
        self.ganador_flor = None
        self.puntos_flor = 0
        self.ganador_abandono = None
        self.puntos_abandono = 0
        self.partida_terminada_por_envido = False
        self.falta_envido_jugada = False

    def jugar(self) -> tuple:
        self.mazo.mezclar()
        self.mazo.repartir(self.jugadores[0], self.jugadores[1])

        # Fase inicial (antes de la primera baza)
        self._fase_inicial()
        if self.finalizada:
            return self._obtener_resultado()

        # Fase de bazas (hasta 3)
        self._fase_bazas()
        return self._obtener_resultado()

    # ---------- FASE INICIAL ----------
    def _fase_inicial(self):
        mano = self.jugadores[self.mano_inicial]
        pie = self._oponente(mano)

        # El mano actúa primero
        self._turno_inicial(mano, pie)
        if self.finalizada:
            return

        # Luego el pie (si no se cantó flor/envido/truco que terminó la mano)
        if not self.finalizada and not self.mesa:
            self._turno_inicial(pie, mano)
            if self.finalizada:
                return

        # Si la mesa tiene 2 cartas, se resuelve la baza
        if len(self.mesa) == 2:
            self._resolver_baza()

    def _turno_inicial(self, jugador, oponente):
        puede_flor = Reglas.tiene_flor(jugador.mano) and not self.flor_cantada
        puede_envido = not self.flor_cantada and not self.envido_cantado
        puede_truco = not self.truco_cantado and self.apuesta_truco == 1

        while True:
            opciones = {
                "fase": "inicial",
                "puede_flor": puede_flor,
                "puede_envido": puede_envido,
                "puede_truco": puede_truco,
                "cartas_disponibles": len(jugador.mano)
            }
            accion = jugador.decidir_accion(opciones)

            if accion == "m":
                self._registrar_abandono(jugador)
                return

            if accion in ("0", "1", "2"):
                idx = int(accion)
                if idx < len(jugador.mano):
                    carta = jugador.sacar_carta_de_mano(idx)
                    self.mesa.append({"jugador": jugador, "carta": carta})
                    print(f"{jugador.nombre} tiró: {carta}")
                    return
                print("Índice inválido.")
                continue

            if accion == "flor" and puede_flor:
                self._cantar_flor(jugador)
                if self.finalizada:
                    return
                # Después de flor, el jugador debe jugar una carta
                self._forzar_carta(jugador, puede_truco=False)
                return

            if accion in ("envido", "real_envido", "falta_envido") and puede_envido:
                self._gestionar_envite(jugador, accion)
                if self.finalizada:
                    return
                if self.falta_envido_jugada:
                    return
                self._forzar_carta(jugador, puede_truco=True)
                return

            if accion == "truco" and puede_truco:
                self._gestionar_truco(jugador, oponente, "truco", 1)
                if self.finalizada:
                    return
                self._forzar_carta(jugador, puede_truco=False)
                return

            print("Opción no válida.")

    def _forzar_carta(self, jugador, puede_truco):
        while True:
            opciones = {
                "fase": "forzar_carta",
                "puede_truco": puede_truco,
                "cartas_disponibles": len(jugador.mano)
            }
            accion = jugador.decidir_accion(opciones)

            if accion == "m":
                self._registrar_abandono(jugador)
                return

            if accion == "truco" and puede_truco:
                oponente = self._oponente(jugador)
                self._gestionar_truco(jugador, oponente, "truco", 1)
                if self.finalizada:
                    return
                # Después de truco, sigue jugando carta
                self._forzar_carta(jugador, False)
                return

            if accion in ("0", "1", "2"):
                idx = int(accion)
                if idx < len(jugador.mano):
                    carta = jugador.sacar_carta_de_mano(idx)
                    self.mesa.append({"jugador": jugador, "carta": carta})
                    print(f"{jugador.nombre} tiró: {carta}")
                    return
                print("Índice inválido.")
                continue

            print("Opción no válida.")

    # ---------- FASE DE BAZAS ----------
    def _fase_bazas(self):
        self.baza_numero = 1
        primera_parda = False

        while self.baza_numero <= 3 and not self.finalizada:
            print(f"\n--- Baza {self.baza_numero} ---")
            orden = self._orden_de_juego()
            self.mesa = []

            for jugador in orden:
                puede_truco = not self.truco_cantado and self.apuesta_truco == 1
                puede_envido = (self.baza_numero == 1 and not self.envido_cantado and not self.flor_cantada)
                self._turno_baza(jugador, puede_truco, puede_envido)
                if self.finalizada:
                    return

            if len(self.mesa) == 2:
                res = Reglas.comparar_cartas(self.mesa[0]["carta"], self.mesa[1]["carta"])
                if res == 1:
                    ganador = self.mesa[0]["jugador"]
                elif res == 2:
                    ganador = self.mesa[1]["jugador"]
                else:
                    ganador = None

                if ganador:
                    print(f"--> Ganó la baza: {ganador.nombre}")
                    self.bazas_ganadas[ganador.nombre] += 1
                    self.ganador_baza_anterior = ganador
                else:
                    print("--> Parda")
                    if self.baza_numero == 1:
                        primera_parda = True

                if self._mano_decidida(primera_parda):
                    ganador_nombre = self._determinar_ganador_mano(primera_parda)
                    if ganador_nombre:
                        self.ganador_truco = ganador_nombre
                        self.puntos_truco = self.apuesta_truco
                        self.finalizada = True
                        print(f"🏆 {ganador_nombre} gana el truco con {self.apuesta_truco} punto(s).")
                        return

            self.mesa = []
            self.baza_numero += 1

        if not self.finalizada:
            ganador = self.jugadores[self.mano_inicial]
            self.ganador_truco = ganador.nombre
            self.puntos_truco = self.apuesta_truco
            print(f"Empate, gana el mano: {ganador.nombre}")

    def _turno_baza(self, jugador, puede_truco, puede_envido):
        opciones = {
            "fase": "baza",
            "mesa": self.mesa,
            "puede_truco": puede_truco,
            "puede_envido": puede_envido,
            "cartas_disponibles": len(jugador.mano)
        }
        accion = jugador.decidir_accion(opciones)

        if accion == "m":
            self._registrar_abandono(jugador)
            return

        if accion == "truco" and puede_truco:
            oponente = self._oponente(jugador)
            self._gestionar_truco(jugador, oponente, "truco", 1)
            if self.finalizada:
                return
            # Vuelve a jugar
            self._turno_baza(jugador, False, False)
            return

        if accion in ("envido", "real_envido", "falta_envido") and puede_envido:
            self._gestionar_envite(jugador, accion)
            if self.finalizada:
                return
            self._turno_baza(jugador, puede_truco, False)
            return

        if accion in ("0", "1", "2"):
            idx = int(accion)
            if idx < len(jugador.mano):
                carta = jugador.sacar_carta_de_mano(idx)
                self.mesa.append({"jugador": jugador, "carta": carta})
                print(f"{jugador.nombre} tiró: {carta}")
                return
            print("Índice inválido, se va al mazo.")
            self._registrar_abandono(jugador)
            return

        print("Acción no válida, se va al mazo.")
        self._registrar_abandono(jugador)

    # ---------- GESTIÓN DE ENVIDO (CORREGIDA) ----------
    def _gestionar_envite(self, proponente, tipo):
        otro = self._oponente(proponente)
        puntos_apostados = self._calcular_puntos_envido(tipo)
        es_falta = (tipo == "falta_envido")
        apuesta_anterior = 1
        apuesta_actual = tipo

        # Definir respuestas válidas según el tipo de envite
        respuestas_validas = ["quiero", "no_quiero"]
        if tipo == "envido":
            respuestas_validas.extend(["real_envido", "falta_envido"])
        elif tipo == "real_envido":
            respuestas_validas.append("falta_envido")
        # Si es "falta_envido", solo "quiero" y "no_quiero"

        while True:
            respuesta = otro.decidir_accion({
                "fase": "respuesta_envite",
                "apuesta_actual": apuesta_actual
            })

            # Validar respuesta
            if respuesta not in respuestas_validas:
                print(f"⚠️ {respuesta} no es válido para {tipo}. Se asume 'no quiero'.")
                respuesta = "no_quiero"

            if respuesta == "quiero":
                p_prop = Reglas.calcular_envido(proponente.mano)
                p_otro = Reglas.calcular_envido(otro.mano)
                ganador = proponente if p_prop > p_otro else otro if p_otro > p_prop else self.jugadores[self.mano_inicial]

                print(f"🏆 Envido: {ganador.nombre} gana con {max(p_prop, p_otro)} pts.")
                self.ganador_envido = ganador.nombre
                self.puntos_envido = puntos_apostados
                self.envido_cantado = True

                if es_falta or apuesta_actual == "falta_envido":
                    self.falta_envido_jugada = True
                    self.finalizada = True
                    if self.tanteador:
                        actual = self.tanteador.puntos.get(ganador.nombre, 0)
                        if actual + puntos_apostados >= 30:
                            self.partida_terminada_por_envido = True
                return

            if respuesta == "no_quiero":
                puntos_ganados = apuesta_anterior if apuesta_anterior > 0 else 1
                print(f"{proponente.nombre} gana el envite, {otro.nombre} no quiso. (+{puntos_ganados} pts)")
                self.ganador_envido = proponente.nombre
                self.puntos_envido = puntos_ganados
                self.envido_cantado = True
                if es_falta:
                    self.falta_envido_jugada = True
                    self.finalizada = True
                return

            if respuesta in ("envido", "real_envido", "falta_envido"):
                apuesta_anterior = puntos_apostados
                if respuesta == "envido":
                    apuesta_actual = "envido"
                    puntos_apostados = 2
                elif respuesta == "real_envido":
                    apuesta_actual = "real_envido"
                    puntos_apostados = 3
                else:  # falta_envido
                    apuesta_actual = "falta_envido"
                    puntos_apostados = self._calcular_falta_envido()
                    es_falta = True
                proponente, otro = otro, proponente
                # Recursión con la nueva apuesta
                self._gestionar_envite(proponente, respuesta)
                return

            # fallback (no debería llegar aquí)
            print("Respuesta no válida, se asume 'no quiero'")
            self.ganador_envido = proponente.nombre
            self.puntos_envido = 1
            self.envido_cantado = True
            if es_falta:
                self.falta_envido_jugada = True
                self.finalizada = True
            return

    def _calcular_puntos_envido(self, tipo):
        if tipo == "envido":
            return 2
        if tipo == "real_envido":
            return 3
        if tipo == "falta_envido":
            return self._calcular_falta_envido()
        return 0

    def _calcular_falta_envido(self):
        if not self.tanteador:
            return 4
        p1 = self.tanteador.puntos.get(self.jugadores[0].nombre, 0)
        p2 = self.tanteador.puntos.get(self.jugadores[1].nombre, 0)
        faltan = 30 - max(p1, p2)
        return max(faltan, 1)

    # ---------- GESTIÓN DE FLOR ----------
    def _cantar_flor(self, jugador):
        self.flor_cantada = True
        print(f"🌸 {jugador.nombre} canta FLOR!")
        otro = self._oponente(jugador)

        respuesta = otro.decidir_accion({"fase": "respuesta_flor"})

        if respuesta == "con_flor_quiero":
            if Reglas.tiene_flor(otro.mano):
                val_j = Reglas.valor_flor(jugador.mano)
                val_o = Reglas.valor_flor(otro.mano)
                ganador = jugador if val_j > val_o else otro if val_o > val_j else self.jugadores[self.mano_inicial]
                print(f"🏆 Flor: {ganador.nombre} gana con {max(val_j, val_o)} pts.")
                self.ganador_flor = ganador.nombre
                self.puntos_flor = 3
            else:
                print(f"❌ {otro.nombre} no tiene flor, pierde.")
                self.ganador_flor = jugador.nombre
                self.puntos_flor = 3
        elif respuesta == "con_flor_me_achico":
            print(f"{otro.nombre} se achica. {jugador.nombre} gana 3 pts.")
            self.ganador_flor = jugador.nombre
            self.puntos_flor = 3
        else:
            print(f"{otro.nombre} no responde bien, se achica.")
            self.ganador_flor = jugador.nombre
            self.puntos_flor = 3

    # ---------- GESTIÓN DE TRUCO ----------
    def _gestionar_truco(self, proponente, respondedor, tipo, puntos):
        print(f"🗣️ {proponente.nombre} canta {tipo.upper()}!")

        # Si no se cantó envido/flor, el respondedor puede cantar envido antes
        if not self.flor_cantada and not self.envido_cantado and tipo == "truco":
            opcion = respondedor.decidir_accion({"fase": "truco_con_envido"})
            if opcion in ("envido", "real_envido", "falta_envido"):
                print(f"🗣️ {respondedor.nombre} canta {opcion.upper()} antes de responder el truco!")
                self._gestionar_envite(respondedor, opcion)
                if self.finalizada:
                    return

        self._respuesta_truco(proponente, respondedor, tipo, puntos)

    def _respuesta_truco(self, proponente, respondedor, tipo_actual, puntos_actuales):
        while True:
            fase = f"respuesta_{tipo_actual}" if tipo_actual != "truco" else "respuesta_truco"
            respuesta = respondedor.decidir_accion({
                "fase": fase,
                "apuesta_actual": tipo_actual
            })

            if respuesta == "quiero":
                if tipo_actual == "truco":
                    self.apuesta_truco = 2
                elif tipo_actual == "retruco":
                    self.apuesta_truco = 3
                elif tipo_actual == "vale_cuatro":
                    self.apuesta_truco = 4
                self.truco_cantado = True
                print(f"✅ {respondedor.nombre} quiere. Apuesta de truco vale {self.apuesta_truco}.")
                return

            if respuesta == "no_quiero":
                print(f"❌ {respondedor.nombre} no quiere. {proponente.nombre} gana {puntos_actuales} punto(s).")
                self.ganador_truco = proponente.nombre
                self.puntos_truco = puntos_actuales
                self.finalizada = True
                return

            if respuesta == "retruco" and tipo_actual == "truco":
                print(f"🗣️ {respondedor.nombre} dice RETRUCO!")
                self._respuesta_truco(respondedor, proponente, "retruco", 2)
                return

            if respuesta == "vale_cuatro" and tipo_actual == "retruco":
                print(f"🗣️ {respondedor.nombre} dice VALE CUATRO!")
                self._respuesta_truco(respondedor, proponente, "vale_cuatro", 3)
                return

            print("Opción no válida, se asume 'no quiero'")
            self.ganador_truco = proponente.nombre
            self.puntos_truco = puntos_actuales
            self.finalizada = True
            return

    # ---------- ABANDONO ----------
    def _registrar_abandono(self, jugador):
        print(f"🏳️ {jugador.nombre} se fue al mazo.")
        ganador = self._oponente(jugador)
        if not self.truco_cantado:
            self.ganador_abandono = ganador.nombre
            self.puntos_abandono = 1
        else:
            self.ganador_truco = ganador.nombre
            self.puntos_truco = self.apuesta_truco
        self.finalizada = True

    # ---------- BAZA / MANO ----------
    def _orden_de_juego(self):
        if not self.ganador_baza_anterior:
            return [self.jugadores[self.mano_inicial], self.jugadores[1 - self.mano_inicial]]
        idx = self.jugadores.index(self.ganador_baza_anterior)
        return [self.jugadores[idx], self.jugadores[1 - idx]]

    def _resolver_baza(self):
        pass  # Ya se resuelve en _fase_bazas

    def _mano_decidida(self, primera_parda):
        if primera_parda:
            return self.baza_numero >= 2 and any(v >= 1 for v in self.bazas_ganadas.values())
        return any(v == 2 for v in self.bazas_ganadas.values())

    def _determinar_ganador_mano(self, primera_parda):
        if primera_parda:
            for nombre, count in self.bazas_ganadas.items():
                if count >= 1:
                    return nombre
            return self.jugadores[self.mano_inicial].nombre
        for nombre, count in self.bazas_ganadas.items():
            if count == 2:
                return nombre
        return None

    def _oponente(self, jugador):
        return self.jugadores[1] if jugador == self.jugadores[0] else self.jugadores[0]

    def _obtener_resultado(self):
        return (
            self.ganador_envido,
            self.puntos_envido,
            self.ganador_truco,
            self.puntos_truco,
            self.ganador_flor,
            self.puntos_flor,
            self.ganador_abandono,
            self.puntos_abandono,
            self.partida_terminada_por_envido
        )