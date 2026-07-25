# src/eventos/eventos.py
class EventManager:
    def __init__(self):
        self.suscriptores = {}

    def suscribir(self, evento, callback):
        self.suscriptores.setdefault(evento, []).append(callback)

    def emitir(self, evento, datos):
        for cb in self.suscriptores.get(evento, []):
            cb(datos)

# En Ronda:
class Ronda:
    def __init__(self, ..., event_manager):
        self.eventos = event_manager

    def _turno_baza(self, ...):
        # ...
        self.eventos.emitir("carta_jugada", {"jugador": jugador.nombre, "carta": str(carta)})