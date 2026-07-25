# src/interfaz/vista_consola.py
class VistaConsola:
    def mostrar_cartas(self, jugador):
        print(f"\n--- Turno de {jugador.nombre} ---")
        for i, c in enumerate(jugador.mano):
            print(f"[{i}] - {c}")

    def pedir_opcion(self, mensaje, opciones_validas=None):
        while True:
            op = input(mensaje).lower()
            if opciones_validas is None or op in opciones_validas:
                return op
            print("Opción inválida.")

    def mostrar_mensaje(self, msg):
        print(msg)