from src.controladores.ronda import Ronda

class Partida:
    def __init__(self, jugador1, jugador2, tanteador):
        self.jugador1 = jugador1
        self.jugador2 = jugador2
        self.tanteador = tanteador
        self.turno_mano = 0

    def iniciar(self):
        print("\n" + "=" * 30)
        print(" ¡ARRANCA LA PARTIDA A 30! ")
        print("=" * 30)

        while not self.tanteador.hay_ganador():
            ronda = Ronda(self.jugador1, self.jugador2, self.turno_mano, self.tanteador)
            resultado = ronda.jugar()

            (ganador_envido, pts_envido,
             ganador_truco, pts_truco,
             ganador_flor, pts_flor,
             ganador_abandono, pts_abandono,
             partida_terminada_por_envido) = resultado

            if ganador_flor:
                self.tanteador.sumar_puntos(ganador_flor, pts_flor)
                print(f"🌸 {ganador_flor} suma {pts_flor} puntos por flor.")
            if ganador_envido:
                self.tanteador.sumar_puntos(ganador_envido, pts_envido)
                print(f"🃏 {ganador_envido} suma {pts_envido} puntos por envido.")
            if ganador_truco:
                self.tanteador.sumar_puntos(ganador_truco, pts_truco)
                print(f"🎯 {ganador_truco} suma {pts_truco} puntos por truco.")
            if ganador_abandono:
                self.tanteador.sumar_puntos(ganador_abandono, pts_abandono)
                print(f"🏳️ {ganador_abandono} suma {pts_abandono} punto porque el rival se fue al mazo.")

            self.tanteador.mostrar_pizarra()

            if partida_terminada_por_envido or self.tanteador.hay_ganador():
                break

            self.turno_mano = 1 - self.turno_mano

        campeon = self.tanteador.obtener_ganador()
        print(f"\n🏆 ¡TERMINÓ LA PARTIDA! El campeón absoluto es: {campeon} 🏆\n")