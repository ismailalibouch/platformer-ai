import pygame
from player import Player

pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Platformer")
clock = pygame.time.Clock()
running = True
dt = 0
g=1500

height_player = 50
width_player = 70

height_ground = 500

player = Player(200, 300, height_player, width_player)
speed = 200
jump_power = -500

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")
    
    pygame.draw.rect(screen, "red", (player.x, player.y, width_player, height_player))


    player.gravity(dt, g, height_ground)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_q]:
        player.move(dt, -1, speed)
    if keys[pygame.K_d]:
        player.move(dt, 1, speed)
    if keys[pygame.K_SPACE]:
        player.jump(dt, jump_power, height_ground) 
    


    pygame.display.flip()
    dt= clock.tick(120)/1000

pygame.quit()

