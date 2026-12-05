import sys, pygame


pygame.init()

size = width, height = 960, 640
speed = [1, 1]
black = 8, 8, 8

screen = pygame.display.set_mode(size)

nave = pygame.image.load("./images/retro_spaceship_160_48.png")
nave_rect = nave.get_rect()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: sys.exit()

    nave_rect = nave_rect.move(speed)
    if nave_rect.left < 0 or nave_rect.right > width:
        speed[0] = -speed[0]
    if nave_rect.top < 0 or nave_rect.bottom > height:
        speed[1] = -speed[1]

    screen.fill(black)
    screen.blit(nave, nave_rect)
    pygame.display.flip()
