
import numpy as np

def dice_score(y_true, y_pred):
    TP = np.sum((y_true == 1) & (y_pred == 1))
    FP = np.sum((y_true == 0) & (y_pred == 1))
    FN = np.sum((y_true == 1) & (y_pred == 0))
    denominator = 2 * TP + FP + FN

    if denominator == 0:
        return 0.0

    return round((2*TP)/denominator,3)
