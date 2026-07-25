from src.modelos.mazo import Mazo
from src.actores.jugador_humano import JugadorHumano
from src.actores.jugador_ia import JugadorIA

def test_reparticion():
    mazo = Mazo()
    mazo.mezclar()
    humano = JugadorHumano("Vos")
    bot = JugadorIA("Bot")
    # Repartir 3 cartas a cada uno
    humano.recibir_cartas(mazo.repartir_lista(3))
    bot.recibir_cartas(mazo.repartir_lista(3))

    print(f"Cartas de {humano.nombre}: {humano.mano}")
    print(f"Cartas de {bot.nombre}: {bot.mano}")
    print(f"Cartas restantes en el mazo: {len(mazo.cartas)}")

if __name__ == "__main__":
    test_reparticion()