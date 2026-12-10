import pygame
import random

pygame.init()
layar = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()

player = pygame.Rect(80, 244, 40, 56)
kecepatan_y = 0
gravitasi = 1800
tanah_y = 300
obstacles = []
kecepatan_obstacle = 320
timer_spawn = 0
interval_spawn = random.uniform(1.1, 1.8)
game_over = False
font = pygame.font.Font(None, 48)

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

    if not game_over:
        timer_spawn += dt
        if timer_spawn >= interval_spawn:
            timer_spawn = 0
            obstacles.append(pygame.Rect(820, 272, 36, 28))
            interval_spawn = random.uniform(1.1, 1.8)
        obstacles = [o for o in obstacles if o.right > 0]
        for obstacle in obstacles:
            obstacle.x -= kecepatan_obstacle * dt
            if player.colliderect(obstacle):
                game_over = True

    layar.fill((135, 206, 235))
    pygame.draw.rect(layar, (90, 160, 90), (0, tanah_y, 800, 100))
    pygame.draw.rect(layar, (220, 80, 80), player, border_radius=8)
    for obstacle in obstacles:
        pygame.draw.rect(layar, (90, 70, 160), obstacle, border_radius=6)
    if game_over:
        teks = font.render("Game Over", True, (40, 40, 40))
        layar.blit(teks, teks.get_rect(center=(400, 160)))
    pygame.display.flip()

pygame.quit()
