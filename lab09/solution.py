import numpy as np

def make_hours():
    return np.arange(0,22,3).tolist()

def vector_report(values):
    values = np.asarray(values, dtype=float)
    return {
        "third": values[2],
        "last": values[-1],
        "middle": values[2:6].tolist(),
        "every_second": values[::2].tolist(),
        "reversed": values[::-1].tolist(),
    }

def change_vector(values):
    valu = np.asarray(values, dtype=float).copy()
    valu[2:5] = 99
    valu[::2] = -1
    return valu.tolist()

def cap_above(values, limit):
    valu = np.asarray(values, dtype=float).copy()
    mask = valu > limit
    valu[mask] = limit
    return valu.tolist()

def celsius_to_fahrenheit(values):
    return (np.asarray(values, dtype=float) * 9 / 5 + 32).tolist()




