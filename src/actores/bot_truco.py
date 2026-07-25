import random
from src.actores.jugador import Jugador
from src.modelos.reglas import Reglas

class BotTruco(Jugador):
    def __init__(self, nombre="Bot", nivel="medio"):
        super().__init__(nombre)
        self.nivel = nivel
        self.frases = [
            "¡Mira que te voy a ganar!",
            "¡Truco, che!",
            "¡No me achico!",
            "¡Envido!",
            "¡Falta envido!",
            "¡Retruco!",
            "¡Vale cuatro!",
            "¡Flor!",
            "¡Con flor quiero!",
            "¡Me achico, pero por ahora...",
            "¡Qué suerte tenés!",
            "¡Vamos, dale!",
            "¡A jugar se ha dicho!",
            "¡Esto es Truco, papá!",
            "¡No te confíes!",
            "¡Cuidado con el Gordo!",
        ]
        self.frase_actual = "..."

    def decidir_accion(self, estado_mesa: dict) -> str:
        fase = estado_mesa.get("fase", "baza")
        validas = self._acciones_validas(estado_mesa)

        if fase == "inicial":
            accion = self._decidir_inicial(estado_mesa, validas)
        elif fase == "forzar_carta":
            accion = self._decidir_forzar_carta(estado_mesa, validas)
        elif fase == "baza":
            accion = self._decidir_baza(estado_mesa, validas)
        elif fase == "respuesta_envite":
            accion = self._decidir_respuesta_envite(estado_mesa, validas)
        elif fase == "respuesta_truco":
            accion = self._decidir_respuesta_truco(estado_mesa, validas)
        elif fase == "respuesta_retruco":
            accion = self._decidir_respuesta_retruco(estado_mesa, validas)
        elif fase == "respuesta_vale_cuatro":
            accion = self._decidir_respuesta_vale_cuatro(estado_mesa, validas)
        elif fase == "respuesta_flor":
            accion = self._decidir_respuesta_flor(estado_mesa, validas)
        elif fase == "truco_con_envido":
            accion = self._decidir_truco_con_envido(estado_mesa, validas)
        else:
            if self.mano:
                accion = "0"
            else:
                accion = "m"

        if accion == "m":
            self.frase_actual = "Me retiro, che..."
        elif accion == "no_quiero":
            self.frase_actual = "No quiero, no me arriesgo."
        else:
            self.frase_actual = random.choice(self.frases)

        print(f"[BOT] Decisión: {accion}")
        return accion

    def _acciones_validas(self, estado):
        fase = estado.get("fase", "baza")
        validas = ["m"]

        if fase == "inicial":
            if estado.get("puede_flor"):
                validas.append("flor")
            if estado.get("puede_envido"):
                validas.extend(["envido", "real_envido", "falta_envido"])
            if estado.get("puede_truco"):
                validas.append("truco")

        elif fase == "forzar_carta":
            if estado.get("puede_truco"):
                validas.append("truco")

        elif fase == "baza":
            if estado.get("puede_truco"):
                validas.append("truco")

        elif fase == "respuesta_envite":
            apuesta_actual = estado.get("apuesta_actual", "envido")
            validas = ["quiero", "no_quiero"]
            if apuesta_actual == "envido":
                validas.extend(["real_envido", "falta_envido"])
            elif apuesta_actual == "real_envido":
                validas.append("falta_envido")
            # Si es "falta_envido", solo "quiero" y "no_quiero"

        elif fase == "respuesta_truco":
            validas = ["quiero", "no_quiero", "retruco"]

        elif fase == "respuesta_retruco":
            validas = ["quiero", "no_quiero", "vale_cuatro"]

        elif fase == "respuesta_vale_cuatro":
            validas = ["quiero", "no_quiero"]

        elif fase == "respuesta_flor":
            validas = ["con_flor_quiero", "con_flor_me_achico"]

        elif fase == "truco_con_envido":
            validas = ["envido", "real_envido", "falta_envido", "sigo"]

        if self.mano:
            for i in range(len(self.mano)):
                validas.append(str(i))
        return validas

    # ---------- DECISIONES ----------
    def _decidir_inicial(self, estado, validas):
        # En la fase inicial, el bot puede cantar flor, envido o truco
        if estado.get("puede_flor") and "flor" in validas:
            if Reglas.tiene_flor(self.mano):
                valor = Reglas.valor_flor(self.mano)
                if valor >= 25:
                    return "flor"
                if random.random() < 0.4:
                    return "flor"

        if estado.get("puede_envido"):
            envido_val = Reglas.calcular_envido(self.mano)
            if envido_val >= 30:
                return "falta_envido"
            elif envido_val >= 27:
                return "real_envido"
            elif envido_val >= 24:
                return "envido"
            elif envido_val >= 22 and random.random() < 0.3:
                return "envido"

        if estado.get("puede_truco") and "truco" in validas:
            if self._mano_fuerte_para_truco():
                return "truco"

        # Si no canta nada, debe jugar una carta (pero en la fase inicial todavía no se juega)
        # Por lo tanto, retornamos "sigo" para indicar que no canta envido/truco/flor
        return "sigo"

    def _decidir_forzar_carta(self, estado, validas):
        if estado.get("puede_truco") and "truco" in validas:
            if self._mano_fuerte_para_truco():
                return "truco"
        if self.mano:
            return self._decidir_carta_baza(estado)
        return "m"

    def _decidir_baza(self, estado, validas):
        if estado.get("puede_truco") and "truco" in validas:
            if self._mano_fuerte_para_truco():
                return "truco"
        if self.mano:
            return self._decidir_carta_baza(estado)
        return "m"

    def _decidir_carta_inicial(self):
        carta = max(self.mano, key=lambda c: c.fuerza_truco)
        idx = self.mano.index(carta)
        print(f"[BOT] Elige carta inicial: {carta} (índice {idx})")
        return str(idx)

    def _decidir_carta_baza(self, estado):
        mesa = estado.get("mesa", [])
        if mesa:
            carta_oponente = mesa[-1]["carta"]
            for i, carta in enumerate(self.mano):
                if carta.fuerza_truco > carta_oponente.fuerza_truco:
                    print(f"[BOT] Juega carta ganadora: {carta} (índice {i})")
                    return str(i)
            carta_debil = min(self.mano, key=lambda c: c.fuerza_truco)
            idx = self.mano.index(carta_debil)
            print(f"[BOT] Juega carta débil: {carta_debil} (índice {idx})")
            return str(idx)
        else:
            carta = max(self.mano, key=lambda c: c.fuerza_truco)
            idx = self.mano.index(carta)
            print(f"[BOT] Juega carta fuerte (sin mesa): {carta} (índice {idx})")
            return str(idx)

    def _decidir_respuesta_envite(self, estado, validas):
        apuesta_actual = estado.get("apuesta_actual", "envido")
        envido_val = Reglas.calcular_envido(self.mano)

        if apuesta_actual == "falta_envido":
            if envido_val >= 28:
                return "quiero"
            else:
                return "no_quiero"

        if envido_val >= 30:
            if "falta_envido" in validas:
                return "falta_envido"
            return "quiero"
        elif envido_val >= 27:
            if "real_envido" in validas and apuesta_actual == "envido":
                return "real_envido"
            return "quiero"
        elif envido_val >= 24:
            if "real_envido" in validas and apuesta_actual == "envido":
                return "real_envido"
            return "quiero"
        elif envido_val >= 22:
            return "quiero"
        if random.random() < 0.2:
            return "quiero"
        return "no_quiero"

    def _decidir_respuesta_truco(self, estado, validas):
        if self._mano_fuerte_para_truco():
            return "retruco"
        if self._mano_regular_para_truco():
            return "quiero"
        if random.random() < 0.1:
            return "quiero"
        return "no_quiero"

    def _decidir_respuesta_retruco(self, estado, validas):
        if self._mano_fuerte_para_truco():
            return "vale_cuatro"
        if self._mano_regular_para_truco():
            return "quiero"
        return "no_quiero"

    def _decidir_respuesta_vale_cuatro(self, estado, validas):
        if self._mano_fuerte_para_truco():
            return "quiero"
        return "no_quiero"

    def _decidir_respuesta_flor(self, estado, validas):
        if Reglas.tiene_flor(self.mano):
            return "con_flor_quiero"
        return "con_flor_me_achico"

    def _decidir_truco_con_envido(self, estado, validas):
        envido_val = Reglas.calcular_envido(self.mano)
        if envido_val >= 28:
            return "real_envido"
        elif envido_val >= 25:
            return "envido"
        return "sigo"

    def _mano_fuerte_para_truco(self):
        fuertes = [c for c in self.mano if c.fuerza_truco >= 10]
        return len(fuertes) >= 2

    def _mano_regular_para_truco(self):
        fuertes = [c for c in self.mano if c.fuerza_truco >= 10]
        return len(fuertes) >= 1