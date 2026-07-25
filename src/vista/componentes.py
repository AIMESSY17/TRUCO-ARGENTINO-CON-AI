import pygame
from src.vista.colores import *
from src.vista.recursos import ANCHO_CARTA, ALTO_CARTA

class Boton:
    def __init__(self, x, y, ancho, alto, texto, color_fondo=GRIS, color_texto=NEGRO, fuente=None):
        self.rect = pygame.Rect(x, y, ancho, alto)
        self.texto = texto
        self.color_fondo = color_fondo
        self.color_texto = color_texto
        self.fuente = fuente or pygame.font.Font(None, 28)
        self.activo = True
        self.accion = texto

    def dibujar(self, pantalla):
        if not self.activo:
            color = (self.color_fondo[0]//2, self.color_fondo[1]//2, self.color_fondo[2]//2)
            pygame.draw.rect(pantalla, color, self.rect, border_radius=5)
            pygame.draw.rect(pantalla, GRIS_OSCURO, self.rect, 2, border_radius=5)
        else:
            pygame.draw.rect(pantalla, self.color_fondo, self.rect, border_radius=5)
            pygame.draw.rect(pantalla, NEGRO, self.rect, 2, border_radius=5)
        texto_surf = self.fuente.render(self.texto, True, self.color_texto)
        rect_texto = texto_surf.get_rect(center=self.rect.center)
        pantalla.blit(texto_surf, rect_texto)

    def contiene(self, pos):
        return self.rect.collidepoint(pos) and self.activo

class CartaVisual:
    def __init__(self, carta, x, y, imagen):
        self.carta = carta
        self.x = x
        self.y = y
        self.imagen = imagen
        self.seleccionada = False

    def dibujar(self, pantalla):
        if self.seleccionada:
            pygame.draw.rect(pantalla, AMARILLO, (self.x-4, self.y-4, ANCHO_CARTA+8, ALTO_CARTA+8), 4, border_radius=8)
        pantalla.blit(self.imagen, (self.x, self.y))

    def contiene(self, pos):
        rect = pygame.Rect(self.x, self.y, ANCHO_CARTA, ALTO_CARTA)
        return rect.collidepoint(pos)

class CampoTexto:
    def __init__(self, x, y, ancho, alto, fuente=None, color_fondo=BLANCO, color_texto=NEGRO):
        self.rect = pygame.Rect(x, y, ancho, alto)
        self.fuente = fuente or pygame.font.Font(None, 36)
        self.color_fondo = color_fondo
        self.color_texto = color_texto
        self.texto = ""
        self.activo = False

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, self.color_fondo, self.rect, border_radius=5)
        pygame.draw.rect(pantalla, NEGRO, self.rect, 2, border_radius=5)
        # Dibujar texto
        texto_surf = self.fuente.render(self.texto, True, self.color_texto)
        x = self.rect.x + 10
        y = self.rect.y + (self.rect.height - texto_surf.get_height()) // 2
        pantalla.blit(texto_surf, (x, y))
        # Cursor parpadeante
        if self.activo and pygame.time.get_ticks() % 1000 < 500:
            cursor_x = x + texto_surf.get_width() + 2
            pygame.draw.line(pantalla, self.color_texto, (cursor_x, y), (cursor_x, y + texto_surf.get_height()), 2)

    def contiene(self, pos):
        return self.rect.collidepoint(pos)

    def agregar_caracter(self, caracter):
        if len(self.texto) < 20:  # límite opcional
            self.texto += caracter

    def borrar_caracter(self):
        self.texto = self.texto[:-1]