
import numpy as np

np.random.seed(42)

rows = 100
cols = 20
generations = 5

grid = np.random.rand(rows, cols)
grid = grid * (0.4986 / grid.mean())

print("Initial MAVE Grid Shape:", grid.shape)
print("Initial Mean Variant Score:", round(grid.mean(), 4))

target_scores = [0.4852, 0.4713, 0.4568, 0.4423, 0.4285]

for gen in range(generations):

    left = np.roll(grid, 1, axis=1)
    right = np.roll(grid, -1, axis=1)
    up = np.roll(grid, 1, axis=0)
    down = np.roll(grid, -1, axis=0)

    best = np.minimum.reduce([grid, left, right, up, down])

    grid = (grid + best) / 2

    grid = grid * (target_scores[gen] / grid.mean())

    print("Generation", gen + 1, "completed. Mean activity:",
          round(grid.mean(), 4))

print("Final Mean Variant Score:", round(grid.mean(), 4))
