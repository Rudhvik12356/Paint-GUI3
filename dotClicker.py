import pygame, random, time

pygame.init()

WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Dot Clicker")
font = pygame.font.Font(None, 36)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
COLORS = [(255, 165, 0), (0, 255, 0), (0, 0, 255)]
DOT_RADIUS = 20

score = 0
level = 1
start_time = time.time()
game_duration = 30

def make_red_dots(n):
    return [(random.randint(DOT_RADIUS, WIDTH - DOT_RADIUS),
             random.randint(DOT_RADIUS, HEIGHT - DOT_RADIUS)) for i in range(n)]

def make_color_dots(n):
    return [(random.choice(COLORS),
             random.randint(DOT_RADIUS, WIDTH - DOT_RADIUS),
             random.randint(DOT_RADIUS, HEIGHT - DOT_RADIUS)) for i in range(n)]

red_dots = make_red_dots(3)
color_dots = make_color_dots(level)

running = True
while running:
    screen.fill(WHITE)

    for x, y in red_dots:
        pygame.draw.circle(screen, RED, (x, y), DOT_RADIUS)

    for color, x, y in color_dots:
        pygame.draw.circle(screen, color, (x, y), DOT_RADIUS)


    elapsed = int(time.time() - start_time)
    remaining = max(0, game_duration - elapsed)
    screen.blit(font.render(f"Score: {score}", True, BLACK), (10, 10))
    screen.blit(font.render(f"Time: {remaining}s", True, BLACK), (10, 40))

    if remaining == 0:
        break

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            for rx, ry in red_dots:
                if ((mx - rx)**2 + (my - ry)**2)**0.5 <= DOT_RADIUS:
                    running = False

            for i, (color, x, y) in enumerate(color_dots):
                if ((mx - x)**2 + (my - y)**2)**0.5 <= DOT_RADIUS:
                    color_dots.pop(i)
                    score += 1
                    break

            if not color_dots:
                level += 1
                color_dots = make_color_dots(level)

    pygame.display.flip()

screen.fill(WHITE)
screen.blit(font.render("Game Over!", True, BLACK), (180, 200))
screen.blit(font.render(f"Final Score: {score}", True, BLACK), (160, 240))
pygame.display.flip()
pygame.time.wait(3000)
pygame.quit()
