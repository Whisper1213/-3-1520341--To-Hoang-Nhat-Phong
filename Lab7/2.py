import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

weights = [20, 30, 40, 25, 15, 35, 10, 45, 50, 20]
values = [-40, -60, -70, -50, -30, -65, -20, -80, -90, -35]
ogr = LinearConstraint([weights], -np.inf, 100)
integrality = np.ones_like(values)

res = milp(values, integrality=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], bounds=Bounds(0, 1), constraints=ogr)

print("Weights", res.x)
print("Максимальная ценность:", -res.fun)
