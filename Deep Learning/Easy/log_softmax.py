import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    m = max(scores)
    shifted = scores - m
    return shifted - np.log(sum(np.exp(shifted)))
A = np.array([1, 2, 3])
print(log_softmax(A))