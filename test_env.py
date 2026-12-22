from platformer_env import PlatformerEnv

env = PlatformerEnv()
obs, info = env.reset()

total_reward = 0
terminated = truncated = False
while not (terminated or truncated):
    obs, reward, terminated, truncated, info = env.step(2)
    total_reward += reward

print(total_reward, terminated, truncated, env.steps)