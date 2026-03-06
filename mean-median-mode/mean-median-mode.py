import numpy as np
from collections import Counter

def mean_median_mode(x):
    """
    Compute mean, median, and smallest mode.
    """
    x = np.array(x)
    
    mean = np.mean(x)
    median = np.median(x)

    c = Counter(x)
    Max = max(c.values())

    mode = min([k for k, v in c.items() if v == Max])

    return mean, median, mode