
import json
import pygame
import time

data = "Star Position"

pygame.init()

WIDTH, HEIGHT = pygame.display.get_desktop_sizes()[0]
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()

FPS = 50

pygame.display.set_caption("Simulation")
font = pygame.font.Font("font.ttf")

run = True

with open(f"{data}.txt", "r") as f:
    Star_data = (json.load(f))

def normalise(data, radius):
    ndx = list(map(lambda q: radius*q/data["magnitude"][0] + WIDTH/2, data["x"]))
    ndy = list(map(lambda q: radius*q/data["magnitude"][0] + HEIGHT/2, data["y"]))
    return ndx, ndy


x, y = normalise(Star_data["pos"], 300)


i = 0
while run:

    WIN.fill("Black")

    clock.tick(FPS)

    pygame.draw.circle(WIN, (100, 100, 100), (WIDTH/2, HEIGHT/2), 10)
    pygame.draw.circle(WIN, (255, 255, 255), (x[i], y[i]), 10)

    text = font.render(f"{i}", False, (255,255,255))

    keys_pressed = pygame.key.get_pressed()

    if keys_pressed[pygame.K_n]:
        run = False

    if keys_pressed[pygame.K_RIGHT] and i < len(x)-1:
        i += 1
    if keys_pressed[pygame.K_LEFT] and i > 0:
        i -= 1
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_PERIOD and i < len(x)-1:
                i += 1
            elif event.key == pygame.K_COMMA and i > 0:
                i -= 1

    WIN.blit(text, (10,10))
    pygame.display.flip()

    print(i)


pygame.quit()