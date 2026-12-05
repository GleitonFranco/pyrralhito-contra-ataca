import sys
import pygame
import telas
import objetos

pygame.init()
pygame.mixer.init()

clock = pygame.time.Clock()
screen = pygame.display.set_mode((960, 640)) # 60 x 40 tiles
cor_azul_celeste_claro = (135, 206, 250)
cor_noturna = (0,0,0)
contador_noite = 1
speed = [3,5]
starship_source, starship_rect = objetos.acionar_starship()
cor_tela = cor_noturna
while True:
    time_passed = clock.tick(30) # 30 FPS
    if time_passed > 100:
        continue
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    screen.fill(cor_tela)
    telas.desenhar_tela(screen, telas.aberto1)
    if starship_rect.top < 33*16:
        starship_rect = starship_rect.move(speed)
        if (contador_noite % 15) == 0:
            cor_tela = tuple(x + 8 for x in cor_tela)
    else:
        cor_tela = cor_azul_celeste_claro
    screen.blit(starship_source, starship_rect)
    pygame.display.flip()
    contador_noite += 1

