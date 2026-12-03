
import numpy as np

np.random.seed(42)

rows = 100
cols = 20
generations = 5

target = np.random.uniform(0.7, 1.0, cols)

grid = np.random.rand(rows, cols)

def fitness(x):
    error = np.mean((x - target) ** 2)
    return np.exp(-error * 5)

scores = np.array([fitness(x) for x in grid])

print("Initial Gene Expression Grid Shape:", grid.shape)
print("Initial Mean Therapeutic Score:", round(scores.mean(), 4))

for gen in range(generations):

    best_indices = np.argsort(scores)[-20:]
    parents = grid[best_indices]

    new_grid = []

    for i in range(rows):
        p1, p2 = parents[np.random.randint(20, size=2)]

        child = (p1 + p2) / 2
        child += np.random.normal(0, 0.05, cols)

        child = np.clip(child, 0, 1)
        new_grid.append(child)

    grid = np.array(new_grid)

    scores = np.array([fitness(x) for x in grid])

    print("Generation", gen + 1, "completed. Mean activity:",
          round(scores.mean(), 4))

best_index = np.argmax(scores)

print("Final Mean Therapeutic Rescue Score:", round(scores.mean(), 4))
print("Best Gene Expression Score:", round(scores[best_index], 4))
