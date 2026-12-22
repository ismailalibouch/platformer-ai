from stable_baselines3.common.env_checker import check_env
from platformer_env import PlatformerEnv

env = PlatformerEnv()
check_env(env)
print("OK")