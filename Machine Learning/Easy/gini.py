
import numpy as np

def gini_impurity(y):
    """
    Calculate Gini Impurity for a list of class labels.

    :param y: List of class labels
    :return: Gini Impurity rounded to three decimal places
    """
    counts = {}
    for label in y:
        counts[label] = counts.get(label,0) + 1
    
    gini = 1

    for count in counts.values():
        probability = count/len(y)
        gini -= probability ** 2

    return gini
y = [0, 1, 1, 1, 0]
print(gini_impurity(y))

def gini_impurity_num(y):
    if len(y) == 0:
        return 0

    _, counts = np.unique(y, return_counts=True)
    probabilities = counts / len(y)

    return 1 - np.sum(probabilities ** 2)