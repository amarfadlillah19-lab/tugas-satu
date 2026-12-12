import math
import random
import pygame

pygame.init()
LEBAR, TINGGI = 800, 400
layar = pygame.display.set_mode((LEBAR, TINGGI))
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
mulai = False
skor = 0

font_besar = pygame.font.Font(None, 72)
font = pygame.font.Font(None, 48)
font_kecil = pygame.font.Font(None, 32)

langit_surface = pygame.Surface((LEBAR, tanah_y))
for y in range(tanah_y):
    t = y / tanah_y
    r = int(75 + (195 - 75) * t)
    g = int(165 + (232 - 165) * t)
    b = int(235 + (250 - 235) * t)
    pygame.draw.line(langit_surface, (r, g, b), (0, y), (LEBAR, y))

awan_list = [
    [120.0, 55, 1.0, 22],
    [370.0, 88, 0.8, 16],
    [610.0, 48, 1.15, 26],
    [820.0, 76, 0.9, 19],
]

pohon_list = [
    [90.0, 54, 24],
    [250.0, 66, 28],
    [430.0, 48, 22],
    [610.0, 62, 26],
    [780.0, 52, 23],
]

offset_bukit_jauh = 0.0
offset_bukit_dekat = 0.0
offset_tanah = 0.0
waktu_lari = 0.0


def gambar_matahari(surface):
    glow = pygame.Surface((120, 120), pygame.SRCALPHA)
    pygame.draw.circle(glow, (255, 240, 150, 60), (60, 60), 52)
    pygame.draw.circle(glow, (255, 230, 120, 110), (60, 60), 38)
    surface.blit(glow, (700 - 60, 62 - 60))
    pygame.draw.circle(surface, (255, 215, 70), (700, 62), 26)


def gambar_awan(surface, x, y, skala):
    ix, iy = int(x), int(y)
    r1 = int(18 * skala)
    r2 = int(24 * skala)
    r3 = int(16 * skala)
    pygame.draw.circle(surface, (250, 252, 255), (ix, iy), r1)
    pygame.draw.circle(surface, (250, 252, 255), (ix + int(20 * skala), iy - int(7 * skala)), r2)
    pygame.draw.circle(surface, (250, 252, 255), (ix + int(42 * skala), iy), r3)
    pygame.draw.rect(
        surface,
        (250, 252, 255),
        (ix - int(6 * skala), iy, int(52 * skala), int(16 * skala)),
        border_radius=int(8 * skala),
    )


def gambar_bukit_parallax(surface, offset, warna, dasar_y, tinggi_bukit, lebar_gelombang):
    pts = [(0, dasar_y)]
    for x in range(0, LEBAR + 20, 20):
        sudut = ((x + offset) / lebar_gelombang) * math.pi * 2
        y = dasar_y - int((math.sin(sudut) * 0.5 + 0.5) * tinggi_bukit)
        pts.append((x, y))
    pts.append((LEBAR, dasar_y))
    pygame.draw.polygon(surface, warna, pts)


def gambar_pohon(surface, x, dasar_y, tinggi_pohon, lebar_tajuk):
    ix = int(x)
    batang_w = max(6, lebar_tajuk // 4)
    batang_h = tinggi_pohon // 2
    pygame.draw.rect(
        surface,
        (110, 75, 50),
        (ix - batang_w // 2, dasar_y - batang_h, batang_w, batang_h),
    )
    pygame.draw.circle(
        surface,
        (60, 130, 75),
        (ix, dasar_y - batang_h - lebar_tajuk // 3),
        lebar_tajuk,
    )
    pygame.draw.circle(
        surface,
        (78, 150, 90),
        (ix - lebar_tajuk // 4, dasar_y - batang_h - lebar_tajuk // 2),
        int(lebar_tajuk * 0.72),
    )


def gambar_tanah(surface, offset):
    pygame.draw.rect(surface, (145, 100, 65), (0, tanah_y, LEBAR, TINGGI - tanah_y))
    pygame.draw.rect(surface, (122, 82, 52), (0, tanah_y + 42, LEBAR, TINGGI - tanah_y - 42))
    pygame.draw.rect(surface, (75, 165, 70), (0, tanah_y, LEBAR, 16))
    pygame.draw.rect(surface, (105, 195, 90), (0, tanah_y, LEBAR, 4))
    jarak_rumput = 36
    mulai_x = -int(offset % jarak_rumput)
    for x in range(mulai_x, LEBAR + jarak_rumput, jarak_rumput):
        pygame.draw.polygon(
            surface,
            (85, 178, 78),
            [(x, tanah_y + 2), (x + 5, tanah_y - 5), (x + 10, tanah_y + 2)],
        )
        pygame.draw.polygon(
            surface,
            (65, 148, 62),
            [(x + 16, tanah_y + 16), (x + 21, tanah_y + 22), (x + 26, tanah_y + 16)],
        )
    jarak_garis = 80
    mulai_garis = -int(offset % jarak_garis)
    for x in range(mulai_garis, LEBAR + jarak_garis, jarak_garis):
        pygame.draw.line(surface, (112, 74, 46), (x, tanah_y + 30), (x + 28, tanah_y + 30), 3)
        pygame.draw.line(surface, (100, 66, 40), (x + 38, tanah_y + 58), (x + 62, tanah_y + 58), 3)
        pygame.draw.circle(surface, (105, 70, 44), (x + 16, tanah_y + 78), 3)


def gambar_player(surface, rect, di_udara, fase_lari):
    cx = rect.centerx
    top = rect.top
    bottom = rect.bottom
    if di_udara:
        pygame.draw.line(surface, (45, 55, 85), (cx - 4, bottom - 18), (cx - 12, bottom - 8), 6)
        pygame.draw.rect(surface, (40, 40, 45), (cx - 17, bottom - 10, 10, 5), border_radius=2)
        pygame.draw.line(surface, (65, 80, 120), (cx + 4, bottom - 18), (cx + 12, bottom - 11), 6)
        pygame.draw.rect(surface, (40, 40, 45), (cx + 9, bottom - 13, 10, 5), border_radius=2)
    else:
        ayun = math.sin(fase_lari) * 10
        kaki_belakang_x = cx - ayun
        kaki_depan_x = cx + ayun
        pygame.draw.line(surface, (45, 55, 85), (cx - 2, bottom - 18), (int(kaki_belakang_x), bottom - 4), 6)
        pygame.draw.rect(surface, (35, 35, 40), (int(kaki_belakang_x) - 3, bottom - 5, 11, 5), border_radius=2)
        pygame.draw.line(surface, (65, 80, 120), (cx + 2, bottom - 18), (int(kaki_depan_x), bottom - 4), 6)
        pygame.draw.rect(surface, (45, 45, 50), (int(kaki_depan_x) - 3, bottom - 5, 11, 5), border_radius=2)
    badan_rect = pygame.Rect(cx - 11, top + 20, 22, 22)
    pygame.draw.rect(surface, (220, 75, 75), badan_rect, border_radius=6)
    if di_udara:
        pygame.draw.line(surface, (255, 215, 180), (cx + 4, top + 25), (cx + 15, top + 16), 5)
    else:
        ayun_tangan = math.sin(fase_lari + math.pi) * 7
        pygame.draw.line(surface, (255, 215, 180), (cx + 2, top + 25), (int(cx + 4 + ayun_tangan), top + 36), 5)
    kepala_y = top + 13
    pygame.draw.circle(surface, (255, 215, 180), (cx, kepala_y), 10)
    pygame.draw.circle(surface, (255, 255, 255), (cx + 5, kepala_y - 1), 3)
    pygame.draw.circle(surface, (30, 30, 35), (cx + 6, kepala_y - 1), 1.5)
    pygame.draw.rect(surface, (45, 110, 200), (cx - 10, top + 1, 20, 7), border_top_left_radius=7, border_top_right_radius=7)
    pygame.draw.rect(surface, (35, 90, 170), (cx - 2, top + 6, 16, 4), border_radius=2)


def gambar_siput(surface, rect):
    badan_rect = pygame.Rect(rect.left + 2, rect.bottom - 11, rect.width - 4, 11)
    pygame.draw.rect(surface, (130, 195, 110), badan_rect, border_radius=5)
    kepala_x = rect.left + 7
    kepala_y = rect.bottom - 8
    pygame.draw.circle(surface, (145, 210, 120), (kepala_x, kepala_y), 6)
    pygame.draw.line(surface, (100, 160, 85), (kepala_x - 2, kepala_y - 4), (kepala_x - 5, kepala_y - 11), 2)
    pygame.draw.line(surface, (100, 160, 85), (kepala_x + 2, kepala_y - 4), (kepala_x + 1, kepala_y - 11), 2)
    pygame.draw.circle(surface, (255, 255, 255), (kepala_x - 5, kepala_y - 11), 2.5)
    pygame.draw.circle(surface, (30, 30, 30), (kepala_x - 5, kepala_y - 11), 1.2)
    pygame.draw.circle(surface, (255, 255, 255), (kepala_x + 1, kepala_y - 11), 2.5)
    pygame.draw.circle(surface, (30, 30, 30), (kepala_x + 1, kepala_y - 11), 1.2)
    cangkang_x = rect.right - 13
    cangkang_y = rect.bottom - 15
    pygame.draw.circle(surface, (205, 120, 55), (cangkang_x, cangkang_y), 11)
    pygame.draw.circle(surface, (155, 80, 30), (cangkang_x, cangkang_y), 7, 2)
    pygame.draw.circle(surface, (130, 65, 25), (cangkang_x, cangkang_y), 3)


def gambar_panel_skor(surface, nilai_skor):
    teks_skor = font_kecil.render(f"Skor: {int(nilai_skor)}", True, (255, 255, 255))
    panel_w = teks_skor.get_width() + 24
    panel_h = teks_skor.get_height() + 14
    panel = pygame.Surface((panel_w, panel_h), pygame.SRCALPHA)
    pygame.draw.rect(panel, (20, 28, 42, 160), (0, 0, panel_w, panel_h), border_radius=10)
    pygame.draw.rect(panel, (255, 255, 255, 70), (0, 0, panel_w, panel_h), width=1, border_radius=10)
    surface.blit(panel, (14, 12))
    surface.blit(teks_skor, (26, 19))


def gambar_layar_mulai(surface):
    overlay = pygame.Surface((LEBAR, TINGGI), pygame.SRCALPHA)
    overlay.fill((12, 16, 26, 120))
    surface.blit(overlay, (0, 0))
    teks_judul = font_besar.render("Runner", True, (255, 235, 120))
    surface.blit(teks_judul, teks_judul.get_rect(center=(400, 145)))
    teks = font.render("Tekan SPACE buat mulai", True, (255, 255, 255))
    surface.blit(teks, teks.get_rect(center=(400, 205)))
    teks2 = font_kecil.render("SPACE juga buat lompat menghindari siput", True, (210, 225, 245))
    surface.blit(teks2, teks2.get_rect(center=(400, 248)))


def gambar_game_over(surface, nilai_skor):
    overlay = pygame.Surface((LEBAR, TINGGI), pygame.SRCALPHA)
    overlay.fill((12, 16, 26, 165))
    surface.blit(overlay, (0, 0))
    teks_bayangan = font_besar.render("Game Over", True, (0, 0, 0))
    surface.blit(teks_bayangan, teks_bayangan.get_rect(center=(403, 148)))
    teks = font_besar.render("Game Over", True, (255, 235, 120))
    surface.blit(teks, teks.get_rect(center=(400, 145)))
    teks_skor_akhir = font.render(f"Skor Akhir: {int(nilai_skor)}", True, (255, 255, 255))
    surface.blit(teks_skor_akhir, teks_skor_akhir.get_rect(center=(400, 202)))
    teks2 = font_kecil.render("Tekan SPACE buat main lagi", True, (210, 225, 245))
    surface.blit(teks2, teks2.get_rect(center=(400, 248)))


jalan = True
while jalan:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jalan = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if not mulai:
                mulai = True
            elif game_over:
                obstacles.clear()
                player.bottom = tanah_y
                kecepatan_y = 0
                skor = 0
                game_over = False
            elif player.bottom >= tanah_y:
                kecepatan_y = -720
    kecepatan_y += gravitasi * dt
    player.y += kecepatan_y * dt
    if player.bottom >= tanah_y:
        player.bottom = tanah_y
        kecepatan_y = 0
    if mulai and not game_over:
        skor += dt * 10
        waktu_lari += dt * 14
        offset_bukit_jauh += kecepatan_obstacle * 0.15 * dt
        offset_bukit_dekat += kecepatan_obstacle * 0.30 * dt
        offset_tanah += kecepatan_obstacle * dt
        for awan in awan_list:
            awan[0] -= awan[3] * dt
            if awan[0] < -90:
                awan[0] = LEBAR + 60
        for pohon in pohon_list:
            pohon[0] -= kecepatan_obstacle * 0.45 * dt
            if pohon[0] < -40:
                pohon[0] = LEBAR + 40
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
    layar.blit(langit_surface, (0, 0))
    gambar_matahari(layar)
    for awan in awan_list:
        gambar_awan(layar, awan[0], awan[1], awan[2])
    gambar_bukit_parallax(layar, offset_bukit_jauh, (120, 180, 150), tanah_y, 56, 360)
    gambar_bukit_parallax(layar, offset_bukit_dekat, (88, 155, 102), tanah_y, 34, 240)
    for pohon in pohon_list:
        gambar_pohon(layar, pohon[0], tanah_y, pohon[1], pohon[2])
    gambar_tanah(layar, offset_tanah)
    gambar_player(layar, player, player.bottom < tanah_y, waktu_lari)
    for obstacle in obstacles:
        gambar_siput(layar, obstacle)
    gambar_panel_skor(layar, skor)
    if not mulai:
        gambar_layar_mulai(layar)
    if game_over:
        gambar_game_over(layar, skor)
    pygame.display.flip()

pygame.quit()
