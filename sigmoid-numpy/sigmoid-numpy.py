import numpy as np

def sigmoid(x):
    x = np.asarray(x, dtype = float)
    result = 1 / (1 + np.exp(-x))
    return result