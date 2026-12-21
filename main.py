import pygame
from player import Player
from platforms import *
from flag import Flag

screen_width = 1280
screen_height = 720
game_state = "playing"

pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Platformer")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 72)
running = True
dt = 0
g=1500

import assets

mirror = False
flag_timer = 0
flag_index = 0
walk_timer = 0
walk_index = 0

width_player = 60
height_player = 117
player = Player(200, 300, height_player, width_player)
speed = 200
jump_power = -500


height_ground = 500
level_width = 4000

width_flag = 50
height_flag = 100
x_flag = level_width - 320
y_flag = height_ground - height_flag
flag = Flag(x_flag, y_flag, width_flag, height_flag)

platform_data = [
    (300, 470, 100, 20),
    (450, 400, 150, 20),
    (600, 380, 100, 20),
    (900, 200, 100, 20),    
    (1300, 440, 120, 20),
    (1480, 380, 120, 20),
    (1660, 320, 120, 20),
    (1840, 260, 160, 20),
    (2080, 260, 120, 20),
    (2280, 320, 100, 20),
    (2460, 380, 100, 20),
    (2640, 440, 100, 20),
    (2900, 440, 120, 20),
    (3100, 400, 100, 20),
    (3280, 360, 100, 20),
    (3460, 320, 100, 20),
    (3640, 380, 160, 20),
    (3860, 440, 100, 20),
]

ground = Platform(0, height_ground, level_width, 50)
platforms = [ground] + [Platform(*d) for d in platform_data]

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_state != "playing":
            player = Player(200, 300, height_player, width_player)
            game_state = "playing"

    screen.fill("black")


    if game_state == "playing":
        player.gravity(dt, g)

    walking = False

    camera_x = player.x + player.width/2 - screen_width/2

    if camera_x <= 0:
        camera_x = 0
    elif camera_x >= level_width - screen_width:
        camera_x = level_width - screen_width

    if player.x <= 0 :
        player.x = 0
    elif player.x + player.width >= level_width:
        player.x = level_width - player.width


    sky_x = round(-camera_x * 0.3)
    clouds_x = round(-camera_x * 0.1)
    screen.blit(assets.backgrounds["sky"], (sky_x, 0))
    screen.blit(assets.backgrounds["clouds"], (clouds_x, 10))

    flag_timer += dt
    if flag_timer >= 0.10:
        flag_timer = 0
        flag_index += 1
    if flag_index == len(assets.flag_frames):
       flag_index = 0

    assets.draw_flag(screen, flag, camera_x, flag_index)
    pygame.draw.rect(screen, "red", (flag.x - camera_x, flag.y, flag.width, flag.height), 1)
    
    x = "red"
    for platform in platforms:
        assets.draw_platform(screen, platform, camera_x, platform is ground)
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


    if overlaps(flag, player) and player.on_ground and game_state == "playing":
        game_state = "won"

    if player.y >= screen_height*3/2:
        game_state = "lost" 

    if game_state == "won":
        text_surface = font.render("You won! Press R to restart", True, "white")
        text_rect = text_surface.get_rect(center=(screen_width / 2, screen_height / 2))
        screen.blit(text_surface, text_rect)

    if game_state == "lost":
            text_surface = font.render("You lost! Press R to restart", True, "white")
            text_rect = text_surface.get_rect(center=(screen_width / 2, screen_height / 2))
            screen.blit(text_surface, text_rect)
            
    
    

    previous_x_right = player.x + player.width
    previous_x_left = player.x 


    
    
    if game_state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_q]:
            player.move(dt, -1, speed)
            mirror = True
            walking = True
        if keys[pygame.K_d]:
            player.move(dt, 1, speed)
            mirror = False
            walking = True
        if keys[pygame.K_SPACE]:
            player.jump(jump_power) 

    if walking:
        walk_timer += dt
        if walk_timer >= 1/8 : 
            walk_timer = 0
            walk_index +=1
            if walk_index == 4:
                walk_index = 0
    else:
        walk_timer = 0
        walk_index = 0

    image = assets.player["idle"]
    if walking and player.on_ground:
        image = assets.player["walk"][walk_index]
    if player.v_y < 0:
        image = assets.player["jump"]
    if player.v_y > 0:
        image = assets.player["fall"]   
    
    rect = image.get_rect(midbottom=(player.x + player.width / 2 - camera_x, player.y + player.height))
    screen.blit(pygame.transform.flip(image, mirror, False), (rect.x, rect.y + 7))
    pygame.draw.rect(screen, x, (player.x - camera_x, player.y, width_player, height_player), 1)           

    previous_top = player.y

    pygame.display.flip()
    dt= clock.tick(60)/1000
    

pygame.quit()

