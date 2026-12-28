# Platformer AI

A single-level platformer written in Python with Pygame, and an agent that learns to finish it with reinforcement learning (PPO).

![The game](results/screenshot.png)

## The agent learning
Each GIF shows the agent choosing its preferred action at every frame.

| After 50,000 steps | After 200,000 steps | After 500,000 steps |
|---|---|---|
| ![50,000 steps](results/agent_start.gif) | ![200,000 steps](results/agent_middle.gif) | ![500,000 steps](results/agent_end.gif) |
| Falls early | Gets close to the flag, then falls | Reaches the flag |

## Learning curve
![Learning curve](results/learning_curve.png)

## Key figures
One training run (seed 0).

| Saved agent | Wins over 100 games (sampled actions) | Game with preferred actions |
|---|---|---|
| 50,000 steps | 0 | falls |
| 200,000 steps | 0 | falls near the end |
| 500,000 steps | 40 | reaches the flag in about 19 s |

- First time the flag is reached during training: after about 64,000 steps
- Episodes reaching the flag during training: 80 out of 796

## What I had to fix: the agent stood still
With the first reward, moving to the first hole and falling scored about -0.85, while not moving scored 0. The agent learned not to move and never reached the flag.

Multiplying the progress reward by 10 made trying worthwhile (about +0.5 for the same fall). Both results are in the lower plot above.

## How it works
- **Observation** (5 numbers): horizontal position, height, vertical speed, on the ground or not, distance to the end of the current ground
- **Actions** (5): nothing, left, right, jump, right + jump
- **Reward**: progress to the right (the whole level is worth about 10), +10 for reaching the flag, -1 for falling
- **Episode limit**: 2400 frames (40 s of game)
- **Algorithm**: PPO from Stable-Baselines3 with a small neural network (`MlpPolicy`), `ent_coef=0.01`, trained on CPU

## Run it
```
git clone https://github.com/ismailalibouch/platformer-ai.git
cd platformer-ai
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

| Command | What it does |
|---|---|
| `python main.py` | play the game: `Q` / `D` to move, `Space` to jump, `R` to restart |
| `python train.py` | train the agent (saves models in `models/`) |
| `python results/plot_curve.py` | draw the learning curve |
| `python results/make_gifs.py` | record the GIFs (run `train.py` first) |

## Structure
- `game.py`: game logic, runs without a window
- `main.py`: display and keyboard
- `platformer_env.py`: Gymnasium environment around the game
- `train.py`: PPO training
- `results/`: training logs, plots and GIFs

## Images
The game images (character, tiles, backgrounds, props) are AI-generated.
