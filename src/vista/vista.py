import pygame
import sys
from src.vista.colores import *
from src.vista.recursos import generar_superficie_carta, generar_fondo_mesa, ANCHO_CARTA, ALTO_CARTA
from src.vista.componentes import Boton, CartaVisual

class VistaJuego:
    def __init__(self, ancho=1200, alto=800):
        pygame.init()
        self.ancho = ancho
        self.alto = alto
        self.pantalla = pygame.display.set_mode((ancho, alto))
        pygame.display.set_caption("Truco Argentino")
        self.fondo = generar_fondo_mesa(ancho, alto)
        self.clock = pygame.time.Clock()
        self.fuente = pygame.font.Font(None, 30)
        self.fuente_grande = pygame.font.Font(None, 48)
        self.fuente_pequeña = pygame.font.Font(None, 22)
        self.corriendo = True

        self.mensajes = []
        self.max_mensajes = 12

        self.accion_usuario = None
        self.esperando_accion = False
        self.cartas_humano = []
        self.cartas_bot = []
        self.carta_jugada_humano = None
        self.carta_jugada_bot = None
        self.botones = []
        self.carta_seleccionada_idx = -1

        self.puntos_j1 = 0
        self.puntos_j2 = 0
        self.nombre_j1 = "Jugador"
        self.nombre_j2 = "El Gordo"

        self.frase_bot = ""
        self.mostrar_globo = False

        self.y_cartas_humano = self.alto - ALTO_CARTA - 80
        self.y_cartas_bot = 80
        self.centro_x = self.ancho // 2
        self.centro_y = self.alto // 2

    def limpiar_mesa(self):
        """Limpia solo las cartas jugadas, no las manos."""
        self.carta_jugada_humano = None
        self.carta_jugada_bot = None
        self.mostrar_globo = False
        self.frase_bot = ""

    def actualizar_puntuacion(self, nombre_j1, pts_j1, nombre_j2, pts_j2):
        self.nombre_j1 = nombre_j1
        self.puntos_j1 = pts_j1
        self.nombre_j2 = nombre_j2
        self.puntos_j2 = pts_j2

    def mostrar_mano_humano(self, mano):
        self.cartas_humano = []
        if mano:
            total_ancho = len(mano) * (ANCHO_CARTA + 15) - 15
            inicio_x = (self.ancho - total_ancho) // 2
            for i, carta in enumerate(mano):
                x = inicio_x + i * (ANCHO_CARTA + 15)
                imagen = generar_superficie_carta(carta)
                cv = CartaVisual(carta, x, self.y_cartas_humano, imagen)
                self.cartas_humano.append(cv)

    def mostrar_mano_bot(self, mano, boca_abajo=True):
        self.cartas_bot = []
        if mano:
            total_ancho = len(mano) * (ANCHO_CARTA + 15) - 15
            inicio_x = (self.ancho - total_ancho) // 2
            for i, carta in enumerate(mano):
                x = inicio_x + i * (ANCHO_CARTA + 15)
                if boca_abajo:
                    imagen = pygame.Surface((ANCHO_CARTA, ALTO_CARTA))
                    imagen.fill((0, 0, 100))
                    pygame.draw.rect(imagen, (50, 50, 150), (0, 0, ANCHO_CARTA, ALTO_CARTA), 2)
                    pygame.draw.line(imagen, (100, 100, 200), (0, 0), (ANCHO_CARTA, ALTO_CARTA), 2)
                    pygame.draw.line(imagen, (100, 100, 200), (ANCHO_CARTA, 0), (0, ALTO_CARTA), 2)
                else:
                    imagen = generar_superficie_carta(carta)
                cv = CartaVisual(carta, x, self.y_cartas_bot, imagen)
                self.cartas_bot.append(cv)

    def mostrar_carta_jugada(self, jugador, carta):
        """Coloca la carta en el centro, separada horizontalmente."""
        imagen = generar_superficie_carta(carta)
        x = self.centro_x - ANCHO_CARTA//2
        y = self.centro_y - ALTO_CARTA//2
        if jugador == "humano":
            self.carta_jugada_humano = CartaVisual(carta, x - 90, y, imagen)
        else:
            self.carta_jugada_bot = CartaVisual(carta, x + 90, y, imagen)

    def mostrar_globo_bot(self, frase):
        self.frase_bot = frase
        self.mostrar_globo = True

    def agregar_mensaje(self, texto):
        self.mensajes.append(texto)
        if len(self.mensajes) > self.max_mensajes:
            self.mensajes.pop(0)
        print(f"[VISTA] {texto}")

    def pantalla_inicio(self):
        nombre = ""
        input_activo = True
        reloj = pygame.time.Clock()
        fondo_inicio = generar_fondo_mesa(self.ancho, self.alto)
        titulo = self.fuente_grande.render("TRUCO ARGENTINO", True, DORADO)
        subtitulo = self.fuente.render("Ingresa tu nombre y presiona ENTER", True, BLANCO)

        while input_activo and self.corriendo:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.corriendo = False
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_RETURN and nombre.strip():
                        input_activo = False
                    elif evento.key == pygame.K_BACKSPACE:
                        nombre = nombre[:-1]
                    elif evento.key == pygame.K_ESCAPE:
                        self.corriendo = False
                        pygame.quit()
                        sys.exit()
                    else:
                        if evento.unicode.isalnum() or evento.unicode.isspace():
                            nombre += evento.unicode

            self.pantalla.blit(fondo_inicio, (0, 0))
            self.pantalla.blit(titulo, (self.ancho//2 - titulo.get_width()//2, 150))
            self.pantalla.blit(subtitulo, (self.ancho//2 - subtitulo.get_width()//2, 250))

            ancho_cuadro = 400
            alto_cuadro = 50
            x_cuadro = self.ancho//2 - ancho_cuadro//2
            y_cuadro = 350
            pygame.draw.rect(self.pantalla, BLANCO, (x_cuadro, y_cuadro, ancho_cuadro, alto_cuadro), 2)
            texto_nombre = self.fuente.render(nombre, True, BLANCO)
            self.pantalla.blit(texto_nombre, (x_cuadro + 10, y_cuadro + 10))

            pygame.display.flip()
            reloj.tick(60)

        return nombre

    def obtener_accion(self, opciones):
        self.accion_usuario = None
        self.esperando_accion = True
        self.carta_seleccionada_idx = -1
        self.configurar_botones(opciones)

        while self.esperando_accion and self.corriendo:
            self.procesar_eventos()
            self.dibujar()
            self.clock.tick(60)

        return self.accion_usuario

    def configurar_botones(self, opciones):
        self.botones = []
        y = self.alto - 50
        x = 50
        espaciado = 120

        for op in opciones:
            if isinstance(op, tuple):
                texto, accion = op
            else:
                texto = op
                accion = op

            if texto == "Jugar Carta":
                texto = "Jugar"
                accion = "Jugar"

            activo = True
            if accion == "Jugar":
                activo = (self.carta_seleccionada_idx != -1)

            boton = Boton(x, y, 120, 40, texto, color_fondo=AZUL if activo else GRIS)
            boton.activo = activo
            boton.accion = accion
            self.botones.append(boton)
            x += espaciado
            if x > self.ancho - 100:
                x = 50
                y += 50

    def procesar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.corriendo = False
                pygame.quit()
                sys.exit()
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                pos = pygame.mouse.get_pos()
                if self.esperando_accion:
                    self.manejar_clic(pos)
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.corriendo = False
                    pygame.quit()
                    sys.exit()
                if evento.key in (pygame.K_0, pygame.K_1, pygame.K_2) and self.esperando_accion:
                    idx = evento.key - pygame.K_0
                    if idx < len(self.cartas_humano):
                        self.accion_usuario = str(idx)
                        self.esperando_accion = False

    def manejar_clic(self, pos):
        for boton in self.botones:
            if boton.contiene(pos):
                accion = boton.accion
                if accion == "Jugar":
                    if self.carta_seleccionada_idx != -1:
                        self.accion_usuario = str(self.carta_seleccionada_idx)
                    else:
                        return
                else:
                    self.accion_usuario = accion
                self.esperando_accion = False
                return

        for i, cv in enumerate(self.cartas_humano):
            if cv.contiene(pos):
                if self.carta_seleccionada_idx == i:
                    self.carta_seleccionada_idx = -1
                else:
                    self.carta_seleccionada_idx = i
                for b in self.botones:
                    if b.accion == "Jugar":
                        b.activo = (self.carta_seleccionada_idx != -1)
                return

    def dibujar(self):
        self.pantalla.blit(self.fondo, (0, 0))
        self.dibujar_puntuacion()

        # Dibujar cartas del bot (arriba)
        for cv in self.cartas_bot:
            cv.dibujar(self.pantalla)

        # Dibujar cartas jugadas (centro)
        if self.carta_jugada_humano:
            self.carta_jugada_humano.dibujar(self.pantalla)
        if self.carta_jugada_bot:
            self.carta_jugada_bot.dibujar(self.pantalla)

        # Dibujar cartas del humano (abajo)
        for cv in self.cartas_humano:
            cv.dibujar(self.pantalla)

        # Botones
        for boton in self.botones:
            boton.dibujar(self.pantalla)

        if self.mostrar_globo and self.frase_bot:
            self.dibujar_globo_bot()

        self.dibujar_mensajes()
        pygame.display.flip()

    def dibujar_puntuacion(self):
        rect = pygame.Rect(10, 10, 350, 60)
        s = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        s.fill((0,0,0,160))
        self.pantalla.blit(s, rect)
        texto = f"{self.nombre_j1}: {self.puntos_j1}  |  {self.nombre_j2}: {self.puntos_j2}"
        surf = self.fuente_grande.render(texto, True, BLANCO)
        self.pantalla.blit(surf, (20, 20))

    def dibujar_mensajes(self):
        y = 120
        for msg in self.mensajes:
            surf = self.fuente_pequeña.render(msg, True, BLANCO)
            fondo = pygame.Surface((surf.get_width()+16, surf.get_height()+6), pygame.SRCALPHA)
            fondo.fill((0,0,0,180))
            self.pantalla.blit(fondo, (self.ancho - surf.get_width() - 30, y))
            self.pantalla.blit(surf, (self.ancho - surf.get_width() - 22, y+3))
            y += 28

    def dibujar_globo_bot(self):
        x = 20
        y = 80
        ancho = 300
        alto = 60
        pygame.draw.rect(self.pantalla, (255, 255, 200), (x, y, ancho, alto), border_radius=10)
        pygame.draw.rect(self.pantalla, NEGRO, (x, y, ancho, alto), 2, border_radius=10)
        pygame.draw.polygon(self.pantalla, (255, 255, 200), [(x+20, y+alto), (x+30, y+alto+15), (x+40, y+alto)])
        pygame.draw.polygon(self.pantalla, NEGRO, [(x+20, y+alto), (x+30, y+alto+15), (x+40, y+alto)], 2)
        texto = self.fuente_pequeña.render(self.frase_bot, True, NEGRO)
        self.pantalla.blit(texto, (x+10, y+10))