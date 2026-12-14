import numpy as np

def to_categorical(x, n_col=None):
    if n_col is None:
        n_col=max(x)+1
    one_hot=np.zeros((len(x),n_col),dtype=float)
    one_hot[np.arange(len(x)), x] = 1.0
    return one_hot