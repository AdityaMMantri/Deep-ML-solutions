import numpy as np

def make_diagonal(x):
    matrix=np.zeros((len(x),len(x)),dtype=float)
    for i in range(len(x)):
        matrix[i][i]=x[i]
    return matrix
        

print(make_diagonal(x=[1,2,3]))