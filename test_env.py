from platformer_env import PlatformerEnv

env = PlatformerEnv()
obs, info = env.reset()

terminated = truncated = False
while not (terminated or truncated):
    obs, reward, terminated, truncated, info = env.step(2)

print(obs, terminated, truncated, env.steps)