import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Free Fire")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Player setup
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - player_size
player_speed = 5

# Enemy setup
enemy_size = 50
enemy_speed = 3
enemy_list = []

# Bullet setup
bullet_size = 10
bullet_speed = 7
bullets = []

# Score
score = 0
font = pygame.font.SysFont("Arial", 24)

# Clock
clock = pygame.time.Clock()

# Functions
def spawn_enemy():
    x_pos = random.randint(0, WIDTH - enemy_size)
    y_pos = -enemy_size
    enemy_list.append([x_pos, y_pos])

def draw_enemies():
    for enemy in enemy_list:
        pygame.draw.rect(screen, RED, (enemy[0], enemy[1], enemy_size, enemy_size))

def move_enemies():
    global score
    for enemy in enemy_list:
        enemy[1] += enemy_speed
        if enemy[1] > HEIGHT:
            enemy_list.remove(enemy)
            score += 1  # increase score when enemy passes player

def draw_player():
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_size, player_size))

def draw_bullets():
    for bullet in bullets:
        pygame.draw.rect(screen, GREEN, (bullet[0], bullet[1], bullet_size, bullet_size))

def move_bullets():
    for bullet in bullets:
        bullet[1] -= bullet_speed
        # Remove bullet if it goes off screen
        if bullet[1] < 0:
            bullets.remove(bullet)

def check_collision():
    global running
    for enemy in enemy_list:
        enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
        player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
        if enemy_rect.colliderect(player_rect):
            running = False  # Game over
        for bullet in bullets:
            bullet_rect = pygame.Rect(bullet[0], bullet[1], bullet_size, bullet_size)
            if enemy_rect.colliderect(bullet_rect):
                if enemy in enemy_list:
                    enemy_list.remove(enemy)
                if bullet in bullets:
                    bullets.remove(bullet)

# Main game loop
running = True
spawn_timer = 0

while running:
    screen.fill(WHITE)
    spawn_timer += 1
    if spawn_timer > 50:  # spawn enemy every ~50 frames
        spawn_enemy()
        spawn_timer = 0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed
    if keys[pygame.K_SPACE]:
        if len(bullets) < 5:  # limit bullets on screen
            bullets.append([player_x + player_size//2 - bullet_size//2, player_y])

    move_enemies()
    move_bullets()
    check_collision()
    draw_player()
    draw_enemies()
    draw_bullets()

    # Draw score
    score_text = font.render(f"Score: {score}", True, (0,0,0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)  # 60 FPS

pygame.quit()
