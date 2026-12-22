import pygame
from game import Game

screen_width = 1280
screen_height = 720

pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Platformer")
font = pygame.font.Font(None, 72)
running = True
dt = 0

# must stay after set_mode: assets loads images
import assets

game = Game()

mirror = False
flag_timer = 0
flag_index = 0
walk_timer = 0
walk_index = 0

clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game.game_state != "playing":
            game.reset()

    # actions: 0 nothing, 1 left, 2 right, 3 jump, 4 right+jump, 5 left+jump
    keys = pygame.key.get_pressed()
    move = 0
    if keys[pygame.K_q]:
        move -= 1
    if keys[pygame.K_d]:
        move += 1
    jump = keys[pygame.K_SPACE]
    if move == -1:
        action = 5 if jump else 1
    elif move == 1:
        action = 4 if jump else 2
    else:
        action = 3 if jump else 0

    game.step(action)
    # reset() creates a new Player, so read it again every frame
    player = game.player
    flag = game.flag

    walking = False
    if game.game_state == "playing":
        if keys[pygame.K_q]:
            mirror = True
            walking = True
        if keys[pygame.K_d]:
            mirror = False
            walking = True

    camera_x = player.x + player.width/2 - screen_width/2
    if camera_x <= 0:
        camera_x = 0
    elif camera_x >= game.level_width - screen_width:
        camera_x = game.level_width - screen_width

    screen.fill("black")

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
    for platform in game.platforms:
        assets.draw_platform(screen, platform, camera_x, platform in game.ground_parts)

    if walking:
        walk_timer += dt
        if walk_timer >= 1/8 :
            walk_timer = 0
            walk_index += 1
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
    pygame.draw.rect(screen, x, (player.x - camera_x, player.y, player.width, player.height), 1)

    if game.game_state == "won":
        assets.draw_end_screen(screen, "You won!", "gold")
    if game.game_state == "lost":
        assets.draw_end_screen(screen, "You lost!", "firebrick")

    pygame.display.flip()
    dt = clock.tick(60)/1000

pygame.quit()