from platformer_env import PlatformerEnv
platformer = PlatformerEnv()

print(platformer.action_space, platformer.observation_space)

print(platformer._get_obs())