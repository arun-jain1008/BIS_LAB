
import numpy as np

def fitness(x):
    voltage = x[0]
    current = x[1]
    power = voltage * current
    return -power

def gwo(n=20, max_iter=100):

    dim = 2
    lb = np.array([0, 0])
    ub = np.array([240, 10])

    wolves = np.random.uniform(lb, ub, (n, dim))

    alpha = np.zeros(dim)
    beta = np.zeros(dim)
    delta = np.zeros(dim)

    alpha_score = float("inf")
    beta_score = float("inf")
    delta_score = float("inf")

    for t in range(max_iter):

        for i in range(n):
            score = fitness(wolves[i])

            if score < alpha_score:
                delta_score = beta_score
                delta = beta.copy()
                beta_score = alpha_score
                beta = alpha.copy()
                alpha_score = score
                alpha = wolves[i].copy()

            elif score < beta_score:
                delta_score = beta_score
                delta = beta.copy()
                beta_score = score
                beta = wolves[i].copy()

            elif score < delta_score:
                delta_score = score
                delta = wolves[i].copy()

        a = 2 - t * (2 / max_iter)

        for i in range(n):
            for j in range(dim):

                r1, r2 = np.random.rand(), np.random.rand()
                A1 = 2 * a * r1 - a
                C1 = 2 * r2
                D_alpha = abs(C1 * alpha[j] - wolves[i, j])
                X1 = alpha[j] - A1 * D_alpha

                r1, r2 = np.random.rand(), np.random.rand()
                A2 = 2 * a * r1 - a
                C2 = 2 * r2
                D_beta = abs(C2 * beta[j] - wolves[i, j])
                X2 = beta[j] - A2 * D_beta

                r1, r2 = np.random.rand(), np.random.rand()
                A3 = 2 * a * r1 - a
                C3 = 2 * r2
                D_delta = abs(C3 * delta[j] - wolves[i, j])
                X3 = delta[j] - A3 * D_delta

                wolves[i, j] = (X1 + X2 + X3) / 3

        wolves = np.clip(wolves, lb, ub)

    best_voltage = alpha[0]
    best_current = alpha[1]
    best_power = best_voltage * best_current

    return best_voltage, best_current, best_power


v, i, p = gwo()

print("Optimal Voltage:", round(v, 2), "V")
print("Optimal Current:", round(i, 2), "A")
print("Maximum Electrical Power:", round(p, 2), "W")
