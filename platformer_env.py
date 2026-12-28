import gymnasium as gym
from gymnasium import spaces
import numpy as np
from game import Game


class PlatformerEnv(gym.Env):
    def __init__(self):
        super().__init__()
        self.game = Game()
        self.action_space = spaces.Discrete(5)
        self.observation_space = spaces.Box(low = -1, high = 1, shape = (5,), dtype = np.float32)

    def _get_obs(self):
        player = self.game.player
        return np.array([
            player.x / self.game.level_width,
            player.y / 1200,
            player.v_y / 2000,
            float(player.on_ground),
            self._hole_distance() / 1000,
        ], dtype=np.float32)

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.game.reset()
        self.best_x = self.game.player.x
        self.steps = 0
        return self._get_obs(), {}

    def step(self, action):
        self.game.step(action)
        self.steps += 1
        if self.game.player.x > self.best_x: 
            reward = 10 * (self.game.player.x - self.best_x) / self.game.level_width
            self.best_x = self.game.player.x
        else:
            reward = 0
        if self.game.game_state == "won":
            reward += 10
        elif self.game.game_state == "lost":
            reward += -1
        terminated = self.game.game_state != "playing"
        truncated = self.steps >= 2400
        infos = {}
        return self._get_obs(), reward, terminated, truncated, infos

    def _hole_distance(self):
        for ground in self.game.ground_parts:
            end = ground.x + ground.width
            if end > self.game.player.x:
                return end - self.game.player.x
        return 0