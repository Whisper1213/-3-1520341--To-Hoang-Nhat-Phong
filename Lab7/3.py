import numpy as np
from scipy.optimize import Bounds, LinearConstraint, minimize

mu = np.array([0.10, 0.12, 0.15])
sigma = np.array([
    [0.04, 0.01, 0.00],
    [0.01, 0.09, 0.02],
    [0.00, 0.02, 0.16],
])

ogr = [
    LinearConstraint([1, 1, 1], 1, 1),
    LinearConstraint(mu, 0.12, np.inf)
]

res = minimize(lambda w: w @ sigma @ w, [0, 0, 0], method='SLSQP', bounds=Bounds(0, 1), constraints=ogr)
print("Ответ:", res.x)
