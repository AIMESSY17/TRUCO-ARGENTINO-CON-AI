from itertools import groupby
from src.modelos.carta import Carta, Palo

class Reglas:
    @staticmethod
    def calcular_envido(mano: list[Carta]) -> int:
        if not mano:
            return 0
        max_envido = 0
        # Agrupar por palo
        for palo, grupo in groupby(sorted(mano, key=lambda c: c.palo.value), key=lambda c: c.palo):
            cartas = sorted(list(grupo), key=lambda c: c.puntos_envido, reverse=True)
            if len(cartas) >= 2:
                puntos = 20 + cartas[0].puntos_envido + cartas[1].puntos_envido
            else:
                puntos = cartas[0].puntos_envido
            if puntos > max_envido:
                max_envido = puntos
        return max_envido

    @staticmethod
    def comparar_cartas(carta1: Carta, carta2: Carta) -> int:
        if carta1.fuerza_truco > carta2.fuerza_truco:
            return 1  # gana carta1
        if carta2.fuerza_truco > carta1.fuerza_truco:
            return 2  # gana carta2
        return 0      # parda

    @staticmethod
    def tiene_flor(mano: list[Carta]) -> bool:
        return len(set(c.palo for c in mano)) == 1

    @staticmethod
    def valor_flor(mano: list[Carta]) -> int:
        if not Reglas.tiene_flor(mano):
            return 0
        return 20 + sum(c.puntos_envido for c in mano)