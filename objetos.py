import pygame


def acionar_starship():
    starship = pygame.image.load("./images/retro_spaceship_160_48.png")
    starship_rect = starship.get_rect(topleft=(0, 0))
    starship_sound = pygame.mixer.Sound("./sounds/rocket.wav")
    starship_sound.set_volume(0.5)
    starship_sound.play()
    return (starship, starship_rect)
