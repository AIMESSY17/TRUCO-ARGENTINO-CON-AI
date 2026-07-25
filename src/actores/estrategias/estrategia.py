# src/actores/estrategias/estrategia_ia.py (Abstracta)
from abc import ABC, abstractmethod

class EstrategiaIA(ABC):
    @abstractmethod
    def decidir(self, estado_mesa: dict, mano: list) -> str:
        pass

# src/actores/estrategias/estrategia_groq.py
from src.utils.api_client import GroqClient
from .estrategia_ia import EstrategiaIA

class EstrategiaGroq(EstrategiaIA):
    def __init__(self, instrucciones=None):
        self.cliente = GroqClient(instrucciones)

    def decidir(self, estado_mesa, mano):
        return self.cliente.obtener_jugada(estado_mesa, mano).get("accion", "m")

# src/actores/estrategias/estrategia_random.py
import random
class EstrategiaRandom(EstrategiaIA):
    def decidir(self, estado_mesa, mano):
        # Lógica dummy para pruebas
        if mano:
            return random.choice(["0", "1", "2"])
        return "m"