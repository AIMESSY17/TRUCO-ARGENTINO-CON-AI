from src.actores.jugador import Jugador

class JugadorHumano(Jugador):
    def __init__(self, nombre: str):
        super().__init__(nombre)

    def decidir_accion(self, estado_mesa: dict) -> str:
        print(f"\n--- Turno de {self.nombre} ---")
        self._mostrar_mano()

        fase = estado_mesa.get("fase", "baza")

        # ---------- RESPUESTAS ----------
        if fase == "respuesta_envite":
            return self._menu_respuesta_envite(estado_mesa)
        if fase == "respuesta_truco":
            return self._menu_respuesta_truco("retruco")
        if fase == "respuesta_retruco":
            return self._menu_respuesta_truco("vale_cuatro")
        if fase == "respuesta_vale_cuatro":
            return self._menu_respuesta_vale_cuatro()
        if fase == "respuesta_flor":
            return self._menu_respuesta_flor()
        if fase == "truco_con_envido":
            return self._menu_truco_con_envido()

        # ---------- FASE INICIAL / BAZA / FORZAR ----------
        if fase == "inicial":
            return self._menu_inicial(estado_mesa)
        if fase == "forzar_carta":
            return self._menu_forzar_carta(estado_mesa)
        # baza
        return self._menu_baza(estado_mesa)

    def _mostrar_mano(self):
        if self.mano:
            print("Tus cartas:")
            for i, c in enumerate(self.mano):
                print(f"  [{i}] - {c}")
        else:
            print("(No tenés cartas)")

    def _menu_respuesta_envite(self, estado):
        apuesta = estado.get("apuesta_actual", "envido")
        print(f"El rival canta {apuesta}. ¿Qué hacés?")
        while True:
            resp = input("[q] Quiero | [n] No quiero | [s] Subir: ").lower()
            if resp == "q":
                return "quiero"
            if resp == "n":
                return "no_quiero"
            if resp == "s":
                sub = input("[e] Envido | [r] Real envido | [f] Falta envido: ").lower()
                if sub == "e":
                    return "envido"
                if sub == "r":
                    return "real_envido"
                if sub == "f":
                    return "falta_envido"
                print("Opción inválida.")
                continue
            print("Opción inválida.")

    def _menu_respuesta_truco(self, siguiente):
        print(f"Te están cantando truco. ¿Qué hacés?")
        while True:
            if siguiente == "retruco":
                resp = input("[q] Quiero | [n] No quiero | [r] Retruco: ").lower()
                if resp == "q":
                    return "quiero"
                if resp == "n":
                    return "no_quiero"
                if resp == "r":
                    return "retruco"
            else:  # vale_cuatro
                resp = input("[q] Quiero | [n] No quiero | [v] Vale cuatro: ").lower()
                if resp == "q":
                    return "quiero"
                if resp == "n":
                    return "no_quiero"
                if resp == "v":
                    return "vale_cuatro"
            print("Opción inválida.")

    def _menu_respuesta_vale_cuatro(self):
        print("Te están cantando vale cuatro. ¿Qué hacés?")
        while True:
            resp = input("[q] Quiero | [n] No quiero: ").lower()
            if resp == "q":
                return "quiero"
            if resp == "n":
                return "no_quiero"
            print("Opción inválida.")

    def _menu_respuesta_flor(self):
        print("El rival canta flor. ¿Qué hacés?")
        while True:
            resp = input("[q] Con flor quiero | [a] Con flor me achico: ").lower()
            if resp == "q":
                return "con_flor_quiero"
            if resp == "a":
                return "con_flor_me_achico"
            print("Opción inválida.")

    def _menu_truco_con_envido(self):
        print("El rival canta truco. Podés cantar envido antes de responder.")
        while True:
            resp = input("[e] Envido | [r] Real envido | [f] Falta envido | [s] Sigo: ").lower()
            if resp in ("e", "r", "f", "s"):
                return {"e": "envido", "r": "real_envido", "f": "falta_envido", "s": "sigo"}[resp]
            print("Opción inválida.")

    def _menu_inicial(self, estado):
        print("Opciones:")
        if estado.get("puede_flor", False):
            print("  [f] - Cantar flor")
        if estado.get("puede_envido", False):
            print("  [e] - Cantar envido (real o falta)")
        if estado.get("puede_truco", False):
            print("  [t] - Cantar truco")
        for i in range(len(self.mano)):
            print(f"  [{i}] - Jugar esa carta")
        print("  [m] - Irse al mazo")

        while True:
            op = input("Opción: ").lower()
            if op == "f" and estado.get("puede_flor"):
                return "flor"
            if op == "e" and estado.get("puede_envido"):
                sub = input("[e] Envido | [r] Real envido | [f] Falta envido: ").lower()
                if sub == "e":
                    return "envido"
                if sub == "r":
                    return "real_envido"
                if sub == "f":
                    return "falta_envido"
                print("Opción inválida.")
                continue
            if op == "t" and estado.get("puede_truco"):
                return "truco"
            if op in ("0", "1", "2"):
                idx = int(op)
                if idx < len(self.mano):
                    return op
                print("Esa carta no existe.")
                continue
            if op == "m":
                return "m"
            print("Opción inválida.")

    def _menu_forzar_carta(self, estado):
        puede_truco = estado.get("puede_truco", False)
        print("Tenés que jugar una carta (o irte al mazo):")
        for i in range(len(self.mano)):
            print(f"  [{i}] - Jugar esa carta")
        if puede_truco:
            print("  [t] - Cantar truco")
        print("  [m] - Irse al mazo")

        while True:
            op = input("Opción: ").lower()
            if op == "m":
                return "m"
            if op == "t" and puede_truco:
                return "truco"
            if op in ("0", "1", "2"):
                idx = int(op)
                if idx < len(self.mano):
                    return op
                print("Esa carta no existe.")
                continue
            print("Opción inválida.")

    def _menu_baza(self, estado):
        puede_truco = estado.get("puede_truco", False)
        puede_envido = estado.get("puede_envido", False)
        print("Elegí una acción:")
        if puede_truco:
            print("  [t] - Cantar truco")
        if puede_envido:
            print("  [e] - Cantar envido (real o falta)")
        for i in range(len(self.mano)):
            print(f"  [{i}] - Jugar esa carta")
        print("  [m] - Irse al mazo")

        while True:
            op = input("Opción: ").lower()
            if op == "t" and puede_truco:
                return "truco"
            if op == "e" and puede_envido:
                sub = input("[e] Envido | [r] Real envido | [f] Falta envido: ").lower()
                if sub == "e":
                    return "envido"
                if sub == "r":
                    return "real_envido"
                if sub == "f":
                    return "falta_envido"
                print("Opción inválida.")
                continue
            if op in ("0", "1", "2"):
                idx = int(op)
                if idx < len(self.mano):
                    return op
                print("Esa carta no existe.")
                continue
            if op == "m":
                return "m"
            print("Opción inválida.")