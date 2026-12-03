
import numpy as np
import random

# Campus pickup locations
locations = {
    "A": (0, 0),    # Main Gate
    "B": (2, 4),    # Hostel
    "C": (5, 2),    # Library
    "D": (6, 6),    # Canteen
    "E": (8, 3),    # Engineering Block
    "F": (3, 7)     # Sports Complex
}

# Calculate distance between two locations
def distance(a, b):
    x1, y1 = locations[a]
    x2, y2 = locations[b]
    return np.sqrt((x2-x1)**2 + (y2-y1)**2)

# Calculate total route distance
def fitness(route):
    total = 0
    for i in range(len(route)):
        total += distance(
            route[i],
            route[(i+1) % len(route)]
        )
    return total

# Generate a random route
def generate_route():
    return random.sample(list(locations.keys()),
                         len(locations))

# Cuckoo Search Algorithm
def cuckoo_search(n=10, max_iter=100, pa=0.25):

    nests = [generate_route() for _ in range(n)]

    best_nest = min(nests, key=fitness)
    best_distance = fitness(best_nest)

    for iteration in range(max_iter):

        for i in range(n):

            # Generate a new route
            new_route = nests[i].copy()

            # Levy flight-like route modification
            a, b = random.sample(range(len(new_route)), 2)
            new_route[a], new_route[b] = (
                new_route[b], new_route[a]
            )

            # Replace nest if better
            if fitness(new_route) < fitness(nests[i]):
                nests[i] = new_route

        # Abandon some nests
        for i in range(n):
            if random.random() < pa:
                nests[i] = generate_route()

        # Update best solution
        current_best = min(nests, key=fitness)

        if fitness(current_best) < best_distance:
            best_nest = current_best.copy()
            best_distance = fitness(best_nest)

        print("Iteration:", iteration + 1,
              "Best Distance:", round(best_distance, 2))

    return best_nest, best_distance


# Execute algorithm
best_route, best_distance = cuckoo_search()

print("\nOptimal Shuttle Bus Route:")
print(" -> ".join(best_route + [best_route[0]]))
print("Total Distance:",
      round(best_distance, 2), "units")
