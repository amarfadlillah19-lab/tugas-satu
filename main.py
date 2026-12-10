import pygame

pygame.init()
layar = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()

player = pygame.Rect(80, 244, 40, 56)
kecepatan_y = 0
gravitasi = 1800
tanah_y = 300

jalan = True
while jalan:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jalan = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if player.bottom >= tanah_y:
                kecepatan_y = -720

    kecepatan_y += gravitasi * dt
    player.y += kecepatan_y * dt
    if player.bottom >= tanah_y:
        player.bottom = tanah_y
        kecepatan_y = 0

    layar.fill((135, 206, 235))
    pygame.draw.rect(layar, (90, 160, 90), (0, tanah_y, 800, 100))
    pygame.draw.rect(layar, (220, 80, 80), player, border_radius=8)
    pygame.display.flip()

pygame.quit()
