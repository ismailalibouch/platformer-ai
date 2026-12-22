import gymnasium as gym
from gymnasium import spaces
import numpy as np
from game import Game


class PlatformerEnv(gym.Env):
    def __init__(self):
        super().__init__()
        self.game = Game()
        self.action_space = spaces.Discrete(5)
        self.observation_space = spaces.Box(low = -1, high = 1, shape = (4,), dtype = np.float32)

    def _get_obs(self):
        player = self.game.player
        return np.array([
            player.x / self.game.level_width,
            player.y / 1200,
            player.v_y / 2000,
            float(player.on_ground),
        ], dtype=np.float32)

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.game.reset()
        self.steps = 0
        return self._get_obs(), {}

    def step(self, action):
        self.game.step(action)
        self.steps += 1
        reward = 0
        terminated = self.game.game_state != "playing"
        truncated = self.steps >= 2400
        infos = {}
        return self._get_obs(), reward, terminated, truncated, infos

