import random
from src.modelos.carta import Carta, Palo

class Mazo:
    def __init__(self):
        self.cartas = []
        palos = [Palo.ESPADA, Palo.BASTO, Palo.ORO, Palo.COPA]
        numeros = [1, 2, 3, 4, 5, 6, 7, 10, 11, 12]
        for palo in palos:
            for numero in numeros:
                self.cartas.append(Carta(numero, palo))

    def mezclar(self):
        random.shuffle(self.cartas)

    def repartir(self, jugador1, jugador2):
        """Reparte 3 cartas a cada jugador."""
        jugador1.mano = [self.cartas.pop() for _ in range(3)]
        jugador2.mano = [self.cartas.pop() for _ in range(3)]

    def repartir_lista(self, cantidad: int) -> list:
        """Reparte una lista de cartas (útil para tests)."""
        return [self.cartas.pop() for _ in range(cantidad)]