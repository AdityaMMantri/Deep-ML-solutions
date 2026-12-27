import numpy as np

def rmse(y_true, y_pred):
    if y_true.shape != y_pred.shape:
        raise ValueError("Shapes must match.")
    if y_true.size == 0:
        raise ValueError("Arrays must not be empty.")

    mse = np.mean((y_true - y_pred) ** 2)
    return round(float(np.sqrt(mse)), 3)