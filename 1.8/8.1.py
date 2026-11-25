import numpy as np
import scipy
row = np.random.randint(0,5000,10000)
col = np.random.randint(0,5000,10000)
data = np.random.randint(1,10,10000)
co = scipy.sparse.coo_matrix((data,(row,col)),shape=(5000,5000))
print("Ненулей в coo:",co.nnz)
cr = co.tocsr()
print("Ненулей в ccr:",cr.nnz)
u = len(np.unique(np.column_stack((row, col)), axis=0))
print("Уникальных координат:", u)