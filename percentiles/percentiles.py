import numpy as np

def percentiles(x, q):
    x = np.sort(np.asarray(x))
    n = len(x)
    result = []

    for i in q:
        if i == 0:
            result.append(float(x[0]))
        elif i == 100:
            result.append(float(x[-1]))
        else:
            p = i / 100
            index = (n - 1) * p
            int_part = int(index)
            float_part = index - int_part

            if float_part == 0:
                result.append(float(x[int_part]))
            else:
                val = (x[int_part + 1] - x[int_part]) * float_part
                result.append(float(val + x[int_part]))

    return np.array(result)