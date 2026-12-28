"""Record GIFs of the agent at three moments of the training (run after train.py)."""
import os
import sys

# Draw off screen (no window) and work from the project folder
os.environ["SDL_VIDEODRIVER"] = "dummy"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

import pygame
from PIL import Image
from stable_baselines3 import PPO

from platformer_env import PlatformerEnv

SIZE = (1280, 720)  # size of the game screen
GIF_SIZE = (400, 225)  # smaller picture = lighter file
FRAME_SKIP = 6  # keep 1 game frame out of 6: 10 images per second
MODELS = [
    ("models/ppo_50000_steps", "50,000 steps", "results/agent_start.gif"),
    ("models/ppo_200000_steps", "200,000 steps", "results/agent_middle.gif"),
    ("models/ppo_final", "500,000 steps", "results/agent_end.gif"),
]

pygame.init()
screen = pygame.display.set_mode(SIZE)
import assets  # must stay after set_mode: assets loads images

font = pygame.font.Font(None, 72)


def draw(game, label, frame, mirror):
    """Draw the current state of the game, like main.py but without the debug boxes."""
    player = game.player
    camera_x = player.x + player.width / 2 - SIZE[0] / 2
    camera_x = max(0, min(camera_x, game.level_width - SIZE[0]))

    screen.blit(assets.backgrounds["sky"], (round(-camera_x * 0.3), 0))
    screen.blit(assets.backgrounds["clouds"], (round(-camera_x * 0.1), 10))
    assets.draw_flag(screen, game.flag, camera_x, (frame // 6) % len(assets.flag_frames))
    for platform in game.platforms:
        assets.draw_platform(screen, platform, camera_x, platform in game.ground_parts)

    image = assets.player["idle"]
    if player.on_ground and frame > 0:
        image = assets.player["walk"][(frame // 8) % 4]
    if player.v_y < 0:
        image = assets.player["jump"]
    if player.v_y > 0:
        image = assets.player["fall"]
    rect = image.get_rect(midbottom=(player.x + player.width / 2 - camera_x, player.y + player.height))
    screen.blit(pygame.transform.flip(image, mirror, False), (rect.x, rect.y + 7))
    screen.blit(font.render(label, True, "black"), (30, 30))


def snapshot():
    """Copy the pygame screen into a small Pillow image."""
    small = pygame.transform.smoothscale(screen, GIF_SIZE)
    return Image.frombytes("RGB", GIF_SIZE, pygame.image.tobytes(small, "RGB"))


def record(model_path, label):
    """Let the agent play one game, always choosing its preferred action."""
    env = PlatformerEnv()
    model = PPO.load(model_path, device="cpu")
    observation, _ = env.reset()
    frames, frame, mirror, done = [], 0, False, False
    while not done:
        action, _ = model.predict(observation, deterministic=True)
        action = int(action)
        observation, _, terminated, truncated, _ = env.step(action)
        done = terminated or truncated
        frame += 1
        if action == 1:
            mirror = True
        if action in (2, 4):
            mirror = False
        if frame % FRAME_SKIP == 0:
            draw(env.game, label, frame, mirror)
            frames.append(snapshot())
    result = {"won": "Flag reached!", "lost": "Fell", "playing": "Time out"}[env.game.game_state]
    draw(env.game, f"{label} - {result}", frame, mirror)
    frames += [snapshot()] * 15  # hold the last image for 1.5 s
    return frames, result, frame / 60


for model_path, label, output in MODELS:
    frames, result, seconds = record(model_path, label)
    # A GIF holds 256 colors at most: one shared palette of 96 keeps it light
    palette = frames[len(frames) // 2].quantize(96)
    images = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    images[0].save(output, save_all=True, append_images=images[1:], duration=100, loop=0, optimize=True)
    print(f"{output}: {result} after {seconds:.1f} s, {os.path.getsize(output) / 1e6:.1f} MB")

# A still picture for the README
game = PlatformerEnv().game
for _ in range(95):
    game.step(2)
game.step(4)
for _ in range(15):
    game.step(2)
draw(game, "", 100, False)
pygame.image.save(screen, "results/screenshot.png")
