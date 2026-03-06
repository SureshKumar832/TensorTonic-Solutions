import numpy as np

def expected_value_discrete(x, p):
    """
    Returns: float expected value
    """
    X = np.asarray(x)
    p = np.asarray(p)

    if X.shape != p.shape:
        return "Shape of inputs is not same.."

    # check probability sum
    if not np.abs(np.sum(p) - 1) < 1e-6:
        raise ValueError("Probabilities must sum to 1")

    # compute expected value
    result = np.sum(X * p)
    return result