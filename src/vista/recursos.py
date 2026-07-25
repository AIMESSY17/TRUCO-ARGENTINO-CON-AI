# src/vista/recursos.py
import pygame
from src.vista.colores import *
from src.modelos.carta import Carta, Palo

ANCHO_CARTA = 80
ALTO_CARTA = 120
BORDE_CARTA = 4

def generar_superficie_carta(carta: Carta) -> pygame.Surface:
    surf = pygame.Surface((ANCHO_CARTA, ALTO_CARTA), pygame.SRCALPHA)
    surf.fill((255, 255, 255, 0))  # transparencia
    # Fondo blanco con borde
    pygame.draw.rect(surf, BLANCO, (0, 0, ANCHO_CARTA, ALTO_CARTA), border_radius=8)
    pygame.draw.rect(surf, NEGRO, (0, 0, ANCHO_CARTA, ALTO_CARTA), BORDE_CARTA, border_radius=8)
    
    if carta.palo in (Palo.ESPADA, Palo.BASTO):
        color_palo = NEGRO
    else:
        color_palo = ROJO
    
    fuente = pygame.font.Font(None, 32)
    texto_num = fuente.render(str(carta.numero), True, color_palo)
    surf.blit(texto_num, (8, 8))
    
    simbolos = {Palo.ESPADA: "♠", Palo.BASTO: "♣", Palo.ORO: "♦", Palo.COPA: "♥"}
    simbolo = simbolos[carta.palo]
    texto_palo = fuente.render(simbolo, True, color_palo)
    surf.blit(texto_palo, (ANCHO_CARTA - 30, 8))
    
    fuente_grande = pygame.font.Font(None, 56)
    texto_centro = fuente_grande.render(simbolo, True, color_palo)
    rect_centro = texto_centro.get_rect(center=(ANCHO_CARTA//2, ALTO_CARTA//2))
    surf.blit(texto_centro, rect_centro)
    
    texto_num_inv = fuente.render(str(carta.numero), True, color_palo)
    surf.blit(texto_num_inv, (ANCHO_CARTA - 30, ALTO_CARTA - 30))
    
    return surf

def generar_fondo_mesa(ancho, alto):
    surf = pygame.Surface((ancho, alto))
    surf.fill(VERDE_MESA)
    for i in range(0, alto, 20):
        pygame.draw.line(surf, VERDE_OSCURO, (0, i), (ancho, i), 1)
    for i in range(0, ancho, 20):
        pygame.draw.line(surf, VERDE_OSCURO, (i, 0), (i, alto), 1)
    return surf