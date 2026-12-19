from scipy.optimize import linprog

c = [-29, -45, 0, 0]
a_ub = [[1, -1, -3, 0]]
b_ub = [5]
a_eq = [[2, 8, 1, 0], [4, 4, 0, 1]]
b_eq = [60, 60]
ogr = [(0, None), (0, 5), (0, 0.5), (-3, None)]

res = linprog(c, a_ub, b_ub, a_eq, b_eq, ogr)
print("Оптимальный план:", res.x)
print("Максимальная прибыль:", -res.fun)
