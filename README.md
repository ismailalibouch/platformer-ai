# Platformer AI

A single-level platformer written in Python with Pygame, and an agent that learns to finish it with reinforcement learning.

## Status
- Game: done and playable
- Gymnasium environment: in progress
- PPO training: not started

## Tech stack
- Python
- Pygame: the game
- Gymnasium: environment interface for the agent
- Stable-Baselines3 (PPO), built on PyTorch: training
- NumPy: observation vectors

## Run the game
```
git clone https://github.com/ismailalibouch/platformer-ai.git
cd platformer-ai
pip install -r requirements.txt
python main.py
```

Controls: `Q` / `D` to move, `Space` to jump, `R` to restart.

## Structure
- `game.py`: game logic, runs without a window
- `main.py`: display and keyboard
- `platformer_env.py`: Gymnasium wrapper around the game
