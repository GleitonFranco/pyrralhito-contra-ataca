import pygame


def obter_dicionario_tiles():
    dict_tiles = {}
    dict_tiles[","] = obter_tile_surface("./images/chao_escuro.png")
    dict_tiles["="] = obter_tile_surface("./images/terra_escuro.png")
    return dict_tiles

def obter_tile_surface(file):
    source = pygame.image.load(file)
    chao_escuro_rect = source.get_rect(topleft=(0, 0))
    return source.subsurface(chao_escuro_rect)

def desenhar_tela(screen, tela):
    dict_tiles = obter_dicionario_tiles()
    for linha in range(40):
        for coluna in range(60):
            char_tela = tela[linha][coluna]
            if char_tela != " ":
                tile_surface = dict_tiles[char_tela]
                screen.blit(tile_surface, (coluna*16, linha*16))

# 012345678901234567890123456789012345678901234567890123456789

#           012345678901234567890123456789012345678901234567890123456789
aberto1 = ["                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           "                                                            ",
           ",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,",
           "============================================================",
           "============================================================",
           "============================================================",
           "============================================================",]
           
           