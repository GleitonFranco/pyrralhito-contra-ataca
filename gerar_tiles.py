import sys
import pygame

source = pygame.image.load("./images/arcade_platformerV2.png")
source_rect = source.get_rect(topleft=(0, 0))
coord_chao_claro = (208, 110, 16, 16)
coord_chao_escuro = (208, 48, 16, 16) # ,
coord_terra_escuro = (208, 80, 16, 16) # =
coord_tijolo_escuro = (0, 7*16, 16, 16)
coord_gelo = (0, 6*16, 16, 16)
coord_pedra_verde = (9*16, 9*16, 16, 16)
coord_chao = (0, 7*16, 16, 16)

# SALVANDO TILES A PARTIR DAS COORDENADAS
_surface = source.subsurface(coord_pedra_verde)
pygame.image.save(_surface, "./images/pedra_verde.png")


tile_image = source.subsurface(source_rect)
tile_rect_no_screen_0 = tile_image.get_rect(topleft=(0, 0))
#tile_rect_no_screen = tile_image.get_rect(topleft=(580, 400))
