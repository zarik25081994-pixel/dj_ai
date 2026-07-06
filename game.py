import pygame
import random
import sys
import os

# Исправление для Linux: принудительно заставляем инициализировать видеосистему
os.environ['SDL_VIDEO_X11_WMCLASS'] = 'pygame'

# Инициализация Pygame
pygame.init()

# Настройки экрана
WIDTH = 800
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Догони меня!")
clock = pygame.time.Clock()

# Даем системе Linux 200 миллисекунд, чтобы зарегистрировать создание окна
pygame.time.wait(200)

# Шрифты (стандартные системные)
FONT = pygame.font.SysFont(None, 24, bold=True)
BIG_FONT = pygame.font.SysFont(None, 48, bold=True)

# Цвета
SKY_BLUE = (135, 206, 235)
GREEN_GROUND = (34, 139, 34)
YELLOW = (255, 223, 0)
RED = (220, 20, 60)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Игровые переменные
score = 0
game_over = False

# Игрок (Красный квадрат)
hero_w, hero_h = 50, 50
hero_x = 100
hero_y = HEIGHT - hero_h - 20
hero_speed = 6
is_jumping = False
jump_count = 10

# Препятствия (Черные треугольники)
axes = []
AXE_SPEED = 5
axe_spawn_timer = 0

# Монетки (Желтые круги)
coins = []
coin_spawn_timer = 0

def reset_game():
    global score, game_over, hero_x, hero_y, is_jumping, jump_count, axes, coins
    score = 0
    game_over = False
    hero_x = 100
    hero_y = HEIGHT - hero_h - 20
    is_jumping = False
    jump_count = 10
    axes = []
    coins = []

# Первичный опрос событий, чтобы окно сфокусировалось в Linux
pygame.event.pump()

# Главный игровой цикл
running = True
while running:
    clock.tick(60)

    # 1. Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:
        # 2. Управление
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and hero_x > 0:
            hero_x -= hero_speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and hero_x < WIDTH - hero_w:
            hero_x += hero_speed

        # Логика прыжка
        if not is_jumping:
            if keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]:
                is_jumping = True
        else:
            if jump_count >= -10:
                neg = 1 if jump_count >= 0 else -1
                hero_y -= (jump_count ** 2) * 0.5 * neg
                jump_count -= 1
            else:
                is_jumping = False
                jump_count = 10
                hero_y = HEIGHT - hero_h - 20

        # 3. Спавн объектов
        axe_spawn_timer += 1
        if axe_spawn_timer > random.randint(80, 140):
            axe_spawn_timer = 0
            axes.append(pygame.Rect(WIDTH, HEIGHT - 60, 40, 40))

        coin_spawn_timer += 1
        if coin_spawn_timer > random.randint(100, 180):
            coin_spawn_timer = 0
            coins.append(pygame.Rect(WIDTH, random.randint(HEIGHT - 150, HEIGHT - 50), 30, 30))

        # 4. Движение и коллизии
        for axe in axes[:]:
            axe.x -= AXE_SPEED
            if axe.right < 0:
                axes.remove(axe)
                score += 5

            hero_rect = pygame.Rect(hero_x, hero_y, hero_w, hero_h)
            if hero_rect.colliderect(axe):
                game_over = True

        for coin in coins[:]:
            coin.x -= AXE_SPEED
            if coin.right < 0:
                coins.remove(coin)

            hero_rect = pygame.Rect(hero_x, hero_y, hero_w, hero_h)
            if hero_rect.colliderect(coin):
                coins.remove(coin)
                score += 10

    # 5. Отрисовка
    screen.fill(SKY_BLUE)
    pygame.draw.rect(screen, GREEN_GROUND, (0, HEIGHT - 20, WIDTH, 20))

    # Отрисовка объектов
    for axe in axes:
        pygame.draw.polygon(screen, BLACK, [(axe.x + 20, axe.y), (axe.x, axe.y + 40), (axe.x + 40, axe.y + 40)])
    for coin in coins:
        pygame.draw.circle(screen, YELLOW, (coin.x + 15, coin.y + 15), 15)

    # Отрисовка игрока
    pygame.draw.rect(screen, RED, (hero_x, hero_y, hero_w, hero_h), border_radius=5)
    # Очки
    score_text = FONT.render(f"Очки: {score}", True, BLACK)
    screen.blit(score_text, (15, 15))

    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(150)
        screen.blit(overlay, (0, 0))

        go_text = BIG_FONT.render("ИГРА ОКОНЧЕНА", True, RED)
        restart_text = FONT.render("Нажмите 'R' для перезапуска", True, WHITE)
        screen.blit(go_text, (WIDTH // 2 - go_text.get_width() // 2, HEIGHT // 3))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2))

    pygame.display.flip()

pygame.quit()
sys.exit()