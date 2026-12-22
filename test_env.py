from platformer_env import PlatformerEnv

env = PlatformerEnv()
obs, info = env.reset()
print(obs)