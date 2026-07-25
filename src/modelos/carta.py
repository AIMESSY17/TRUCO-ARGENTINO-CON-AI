from enum import Enum

class Palo(Enum):
    ESPADA = "Espada"
    BASTO = "Basto"
    ORO = "Oro"
    COPA = "Copa"

class Carta:
    def __init__(self, numero: int, palo: Palo):
        self.numero = numero
        self.palo = palo
        self.fuerza_truco = self._calcular_fuerza()
        self.puntos_envido = 0 if numero >= 10 else numero

    def _calcular_fuerza(self) -> int:
        # Anchos, sietes, etc.
        if self.numero == 1 and self.palo == Palo.ESPADA:
            return 14
        if self.numero == 1 and self.palo == Palo.BASTO:
            return 13
        if self.numero == 7 and self.palo == Palo.ESPADA:
            return 12
        if self.numero == 7 and self.palo == Palo.ORO:
            return 11
        if self.numero == 3:
            return 10
        if self.numero == 2:
            return 9
        if self.numero == 1:
            return 8
        if self.numero == 12:
            return 7
        if self.numero == 11:
            return 6
        if self.numero == 10:
            return 5
        if self.numero == 7:
            return 4
        if self.numero == 6:
            return 3
        if self.numero == 5:
            return 2
        if self.numero == 4:
            return 1
        return 0

    def __repr__(self):
        return f"{self.numero} de {self.palo.value}"