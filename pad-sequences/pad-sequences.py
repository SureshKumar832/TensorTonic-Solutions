import numpy as np

def pad_sequences(seqs, pad_value=0, max_len=None):
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    r = len(seqs)
    if not max_len:
        max_len = np.max([len(i) for i in seqs])

    result = np.full((r, max_len), pad_value)
    for i in range(r):
        j, n = 0, len(seqs[i])
        while j < n and j < max_len:
            result[i, j] = seqs[i][j]
            j += 1

    return result