import pygame

pygame.init()
layar = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()

jalan = True
while jalan:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jalan = False

    layar.fill((135, 206, 235))
    pygame.draw.rect(layar, (90, 160, 90), (0, 300, 800, 100))
    pygame.draw.line(layar, (60, 110, 60), (0, 300), (800, 300), 4)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
