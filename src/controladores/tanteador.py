class Tanteador:
    def __init__(self, nombre_jugador1, nombre_jugador2):
        self.nombres = [nombre_jugador1, nombre_jugador2]
        self.puntos = {nombre_jugador1: 0, nombre_jugador2: 0}

    def sumar_puntos(self, jugador, cantidad):
        if jugador not in self.puntos:
            return
        self.puntos[jugador] += cantidad
        if self.puntos[jugador] > 30:
            self.puntos[jugador] = 30

    def hay_ganador(self) -> bool:
        return any(p >= 30 for p in self.puntos.values())

    def obtener_ganador(self) -> str:
        for nombre, pts in self.puntos.items():
            if pts >= 30:
                return nombre
        return None

    def _dibujar_fosforos(self, puntos_fase):
        figuras = {
            0: "   ",
            1: " | ",
            2: " |_",
            3: "|_|",
            4: "[ ]",
            5: "[X]"
        }
        completos = puntos_fase // 5
        resto = puntos_fase % 5
        cajas = [figuras[5]] * completos
        if resto > 0:
            cajas.append(figuras[resto])
        while len(cajas) < 3:
            cajas.append("   ")
        return "  ".join(cajas)

    def mostrar_pizarra(self):
        j1, j2 = self.nombres
        p1, p2 = self.puntos[j1], self.puntos[j2]
        malas_j1, buenas_j1 = min(p1, 15), max(0, p1 - 15)
        malas_j2, buenas_j2 = min(p2, 15), max(0, p2 - 15)

        print("\n" + "=" * 35)
        print(f" {j1[:12]:<15} |  {j2[:12]:<15}")
        print("-" * 35)
        print("          MALAS (15)               ")
        print(f" {self._dibujar_fosforos(malas_j1):<15} |  {self._dibujar_fosforos(malas_j2):<15}")
        print(f" ({malas_j1:>2} pts)         |  ({malas_j2:>2} pts)      ")
        print("-" * 35)
        print("         BUENAS (15)               ")
        print(f" {self._dibujar_fosforos(buenas_j1):<15} |  {self._dibujar_fosforos(buenas_j2):<15}")
        print(f" ({buenas_j1:>2} pts)         |  ({buenas_j2:>2} pts)      ")
        print("=" * 35 + "\n")