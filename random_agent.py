from platformer_env import PlatformerEnv

env = PlatformerEnv()

for episode in range(10):
    obs, info = env.reset()
    total_reward = 0
    terminated = truncated = False   
    while not (terminated or truncated):
        action = env.action_space.sample()
        obs, reward, terminated, truncated, info = env.step(action)
        total_reward += reward
    print(episode, total_reward, env.steps)
