import numpy as np

def kernel_function(x1, x2):
    if len(x1) != len(x2):
        raise ValueError("Both vectors must have the same dimensions")
    return sum(a * b for a, b in zip(x1, x2))
