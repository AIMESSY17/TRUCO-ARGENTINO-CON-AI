from abc import ABC, abstractmethod
from typing import List
from src.modelos.carta import Carta

class Jugador(ABC):
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.mano: List[Carta] = []

    def recibir_cartas(self, cartas: List[Carta]):
        self.mano = cartas

    def sacar_carta_de_mano(self, indice: int) -> Carta:
        return self.mano.pop(indice)

    @abstractmethod
    def decidir_accion(self, estado_mesa: dict) -> str:
        pass