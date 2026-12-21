import pygame

def load_image(path, scale = 1):
    image = pygame.image.load(path).convert_alpha()
    width, height = image.get_size()
    new_size = (round(width * scale), round(height * scale))
    return pygame.transform.smoothscale(image, new_size)

player = {
    "idle": load_image("assets/player/idle_2.png", 0.30),
    "walk": [
        load_image("assets/player/walk_v2_1.png", 0.30),
        load_image("assets/player/walk_v2_2.png", 0.30),
        load_image("assets/player/walk_v2_3.png", 0.30),
        load_image("assets/player/walk_v2_4.png", 0.30),
    ],
    "jump": load_image("assets/player/jump.png", 0.30),
    "fall": load_image("assets/player/fall.png", 0.30),
    "hurt": load_image("assets/player/hurt.png", 0.30),
}

tiles = {
    "left": load_image("assets/tiles/platform_left.png", 0.115),
    "middle": load_image("assets/tiles/platform_middle.png", 0.115),
    "right": load_image("assets/tiles/platform_right.png", 0.115),
    "solo": load_image("assets/tiles/solo_block.png", 0.115),
    "dirt": load_image("assets/tiles/dirt_fill.png", 0.115),
}

props = {
    "flag_wave": [
        load_image("assets/props/flag_anim_1.png", 0.19),
        load_image("assets/props/flag_anim_2.png", 0.19),
        load_image("assets/props/flag_anim_3.png", 0.19),
        load_image("assets/props/flag_anim_4.png", 0.19),
        load_image("assets/props/flag_anim_5.png", 0.19),
        load_image("assets/props/flag_anim_6.png", 0.19),
        load_image("assets/props/flag_anim_7.png", 0.19),
        load_image("assets/props/flag_anim_8.png", 0.19),
    ],
}

backgrounds = {
    "sky": load_image("assets/backgrounds/background_loop.png", 1.263),
    "clouds": load_image("assets/backgrounds/clouds_loop.png", 1.263),
}

clouds = backgrounds["clouds"]
backgrounds["clouds"] = pygame.transform.smoothscale(clouds, (clouds.get_width(), 720))

GRASS_OFFSET = 8
OVERLAP = 2

def draw_platform(screen, platform, camera_x, fill_down=False):
    left = tiles["left"]
    middle = tiles["middle"]
    right = tiles["right"]
    dirt = tiles["dirt"]
    screen_width, screen_height = screen.get_size()

    x = round(platform.x - camera_x)
    y = platform.y - GRASS_OFFSET

    if x + platform.width < 0 or x > screen_width:
        return

    if fill_down:
        step_x = dirt.get_width() - OVERLAP
        step_y = dirt.get_height() - OVERLAP
        first_column = max(0, -x // step_x)
        dirt_x = x + first_column * step_x
        while dirt_x < min(x + platform.width, screen_width):
            piece_width = min(dirt.get_width(), x + platform.width - dirt_x)
            for dirt_y in range(platform.y + 10, screen_height, step_y):
                screen.blit(dirt, (dirt_x, dirt_y), (0, 0, piece_width, dirt.get_height()))
            dirt_x += step_x

    screen.blit(left, (x, y + middle.get_height() - left.get_height()))

    middle_x = x + left.get_width() - OVERLAP
    end_x = x + platform.width - right.get_width() + OVERLAP
    step = middle.get_width() - OVERLAP
    while middle_x < end_x:
        if -middle.get_width() < middle_x < screen_width:
            piece_width = min(middle.get_width(), end_x - middle_x)
            screen.blit(middle, (middle_x, y), (0, 0, piece_width, middle.get_height()))
        middle_x += step

    
    screen.blit(right, (x + platform.width - right.get_width(), y))


flag_frames = props["flag_wave"]


def draw_flag(screen, flag, camera_x, flag_index):
    image = flag_frames[flag_index]
    rect = image.get_rect(midbottom=(flag.x + flag.width / 2 - camera_x, flag.y + flag.height))
    screen.blit(image, rect)

font_title = pygame.font.Font(None, 120)
font_hint = pygame.font.Font(None, 48)
overlay = pygame.Surface(pygame.display.get_surface().get_size(), pygame.SRCALPHA)
overlay.fill((0, 0, 0, 150))


def draw_end_screen(screen, title, color):
    screen_width, screen_height = screen.get_size()
    screen.blit(overlay, (0, 0))

    title_surface = font_title.render(title, True, color)
    title_rect = title_surface.get_rect(center=(screen_width / 2, screen_height / 2 - 30))
    screen.blit(title_surface, title_rect)

    hint_surface = font_hint.render("Press R to restart", True, "white")
    hint_rect = hint_surface.get_rect(center=(screen_width / 2, screen_height / 2 + 50))
    screen.blit(hint_surface, hint_rect)