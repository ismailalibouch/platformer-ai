from player import Player
from platforms import *
from flag import Flag


class Game:
    def __init__(self):
        # fixed time step: every step() advances the game by 1/60 s
        self.dt = 1/60
        self.g = 1500
        self.speed = 200
        self.jump_power = -600

        self.width_player = 60
        self.height_player = 117

        self.height_ground = 500
        self.level_width = 4000
        self.fall_limit = 1080  # the player loses below this y

        # the flag and the platforms never change during a game
        width_flag = 50
        height_flag = 100
        x_flag = self.level_width - 120
        y_flag = self.height_ground - height_flag
        self.flag = Flag(x_flag, y_flag, width_flag, height_flag)

        platform_data = [
            (1020, 430, 110, 20),
            (1150, 350, 200, 20),
            (1780, 430, 110, 20),
            (1910, 350, 150, 20),
            (2210, 450, 110, 20),
            (2335, 400, 110, 20),
            (2600, 430, 110, 20),
            (2730, 350, 160, 20),
            (3300, 430, 110, 20),
            (3450, 430, 110, 20),
        ]
        ground_data = [(0, 800), (940, 1500), (1660, 2150), (2450, 2950), (3100, 3600), (3750, 4000)]
        self.ground_parts = [Platform(start, self.height_ground, end - start, 300) for start, end in ground_data]
        self.platforms = self.ground_parts + [Platform(*d) for d in platform_data]

        self.reset()

    def reset(self):
        # everything that changes during a game is (re)created here
        self.player = Player(200, 300, self.height_player, self.width_player)
        self.game_state = "playing"
        self.previous_x_right = self.player.x + self.player.width
        self.previous_x_left = self.player.x
        self.previous_top = self.player.y

    def step(self, action):
        # actions: 0 nothing, 1 left, 2 right, 3 jump, 4 right+jump, 5 left+jump
        dt = self.dt
        player = self.player

        if self.game_state == "playing":
            player.gravity(dt, self.g)

        # keep the player inside the level
        if player.x <= 0:
            player.x = 0
        elif player.x + player.width >= self.level_width:
            player.x = self.level_width - player.width

        # collisions, using the positions from the previous step
        for platform in self.platforms:
            if overlaps(player, platform) and self.previous_x_right <= platform.x:
                player.x = platform.x - player.width
            if overlaps(player, platform) and self.previous_x_left >= platform.x + platform.width:
                player.x = platform.x + platform.width
            if overlaps(player, platform) and player.v_y > 0 and self.previous_top + player.height <= platform.y:
                player.v_y = 0
                player.on_ground = True
                player.y = platform.y - player.height
            if overlaps(player, platform) and player.v_y < 0 and self.previous_top >= platform.y + platform.height:
                player.v_y = 0
                player.y = platform.y + platform.height

        if overlaps(self.flag, player) and player.on_ground and self.game_state == "playing":
            self.game_state = "won"

        if player.y >= self.fall_limit:
            self.game_state = "lost"

        self.previous_x_right = player.x + player.width
        self.previous_x_left = player.x

        # apply the action (same order as before: left, right, jump)
        if self.game_state == "playing":
            if action in (1, 5):
                player.move(dt, -1, self.speed)
            if action in (2, 4):
                player.move(dt, 1, self.speed)
            if action in (3, 4, 5):
                player.jump(self.jump_power)

        self.previous_top = player.y