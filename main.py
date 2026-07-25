import os
from dotenv import load_dotenv
from src.actores.jugador_humano import JugadorHumano
from src.actores.jugador_ia import JugadorIA
from src.controladores.partida import Partida
from src.controladores.tanteador import Tanteador
from src.utils.api_client import INSTRUCCIONES_BOT

load_dotenv()

def main():
    print("--- BIENVENIDO AL TRUCO ARGENTINO ---")
    nombre_jugador = input("¿Cómo te llamás? ")
    jugador1 = JugadorHumano(nombre_jugador)
    jugador2 = JugadorIA("El Gordo", instrucciones=INSTRUCCIONES_BOT)
    tanteador = Tanteador(jugador1.nombre, jugador2.nombre)
    juego = Partida(jugador1, jugador2, tanteador)
    juego.iniciar()

if __name__ == "__main__":
    main()