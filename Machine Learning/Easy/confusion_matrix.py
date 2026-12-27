from collections import Counter

def confusion_matrix(data):
    confusion = Counter(map(tuple,data))
    TP = confusion[(1,1)]
    FP = confusion[(0,1)]
    FN = confusion[(1,0)]
    TN = confusion[(0,0)]
    return [[TP,FN],[FP,TN]]

data = [[1, 1], [1, 0], [0, 1], [0, 0], [0, 1]]
print(confusion_matrix(data))