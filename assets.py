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
    "flag_static": load_image("assets/props/flag_1.png", 0.19),
    "flag_wave": [
        load_image("assets/props/flag_2.png", 0.19),
        load_image("assets/props/flag_3.png", 0.19),
    ],
}

backgrounds = {
    "sky": load_image("assets/backgrounds/background_loop.png", 1.263),
    "clouds": load_image("assets/backgrounds/clouds_loop.png", 1.263),
}
