import pygame

pygame.init()
layar = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Runner")

jalan = True
while jalan:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jalan = False

    pygame.display.flip()
    layar.fill((135, 206, 235))

pygame.quit()
