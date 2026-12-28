from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import CheckpointCallback
from stable_baselines3.common.monitor import Monitor
from platformer_env import PlatformerEnv

env = Monitor(PlatformerEnv(), "results/training")
model = PPO("MlpPolicy", env, ent_coef=0.01, seed=0, verbose=1, device="cpu")
checkpoint = CheckpointCallback(save_freq=50_000, save_path="models", name_prefix="ppo")

model.learn(total_timesteps=500_000, callback=checkpoint)
model.save("models/ppo_final")