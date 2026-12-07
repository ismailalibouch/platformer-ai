import pygame
from player import Player

pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Platformer")
clock = pygame.time.Clock()
running = True

player = Player(200, 300)
dt = 0
speed = 200

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")
    
    pygame.draw.rect(screen, "red", (player.x, player.y, 50, 50))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_q]:
        player.move(dt, -1, speed)
    if keys[pygame.K_d]:
            player.move(dt, 1, speed)


    pygame.display.flip()

    clock.tick(120)

    dt= clock.tick(120)/1000

pygame.quit()