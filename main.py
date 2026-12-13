import pygame
from player import Player
from platforms import *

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

ground = Platform(0,  height_ground, 1280, 50)
platform_1 = Platform(300, 470, 100, 20)
platform_2 = Platform(450, 400, 150, 20)
platform_3 = Platform(600, 380, 100, 20)
platform_4 = Platform(900, 200, 100, 20)

l = [ground, platform_1, platform_2, platform_3, platform_4]

camera_x = 300

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    player.gravity(dt, g)

    camera_x = player.x + player.width/2 - 1280/2

    x = "red"
    for platform in l:
        pygame.draw.rect(screen, "yellow", (platform.x - camera_x, platform.y, platform.width, platform.height))
        if overlaps(player, platform) and previous_x_right <= platform.x :
            player.x = platform.x - player.width
        if overlaps(player, platform) and previous_x_left >= platform.x + platform.width :
            player.x = platform.x + platform.width                     
        if overlaps(player, platform) and player.v_y > 0 and previous_top + player.height <= platform.y:
            player.v_y = 0
            player.on_ground = True
            player.y = platform.y - player.height
        if overlaps(player, platform) and player.v_y < 0 and previous_top >= platform.y + platform.height:
            player.v_y = 0
            player.y = platform.y + platform.height
        
            

    pygame.draw.rect(screen, x, (player.x - camera_x, player.y, width_player, height_player))

    previous_x_right = player.x + player.width
    previous_x_left = player.x 

    keys = pygame.key.get_pressed()
    if keys[pygame.K_q]:
        player.move(dt, -1, speed)
    if keys[pygame.K_d]:
        player.move(dt, 1, speed)
    if keys[pygame.K_SPACE]:
        player.jump(jump_power) 

    previous_top = player.y

    pygame.display.flip()
    dt= clock.tick(120)/1000

pygame.quit()

