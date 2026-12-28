import csv

import matplotlib.pyplot as plt

WINDOW = 20  # number of episodes averaged together
WIN_SCORE = 9  # an episode scoring more than this reached the flag


def load(path):
    """Read a Monitor file: return the score of each episode and the step it ended at."""
    scores, steps, total = [], [], 0
    with open(path) as file:
        next(file)  # skip the metadata line
        for row in csv.DictReader(file):
            total += int(row["l"])
            scores.append(float(row["r"]))
            steps.append(total)
    return scores, steps


def moving_average(values):
    return [sum(values[i - WINDOW:i]) / WINDOW for i in range(WINDOW, len(values) + 1)]


after_scores, after_steps = load("results/training.monitor.csv")
before_scores, before_steps = load("results/before.monitor.csv")

figure, (top, bottom) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)

top.plot(after_steps[WINDOW - 1:], moving_average(after_scores))
top.set_title("Learning curve (progress reward x10)")
top.set_ylabel(f"Mean reward ({WINDOW} episodes)")

for label, scores, steps in [("Before reward fix", before_scores, before_steps),
                             ("After reward fix", after_scores, after_steps)]:
    wins = [100 * (score > WIN_SCORE) for score in scores]
    bottom.plot(steps[WINDOW - 1:], moving_average(wins), label=label)
bottom.set_title("Episodes reaching the flag")
bottom.set_ylabel("Win rate (%)")
bottom.set_xlabel("Training steps")
bottom.legend()

figure.tight_layout()
figure.savefig("results/learning_curve.png", dpi=150)
print("Saved results/learning_curve.png")
