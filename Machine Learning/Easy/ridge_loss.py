import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    y_pred=X@w
    residuals=y_true-y_pred
    mse=np.mean(residuals**2)
    l2_penalty=alpha*np.sum(w**2)
    return float(mse+l2_penalty)
