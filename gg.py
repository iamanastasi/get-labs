import matplotlib.pyplot as plt
import numpy as np
import sys
from pathlib import Path
from scipy.signal import find_peaks

name = sys.argv[1]               # имя файла без .txt   # секунд
k=0.407
b=-11
def read(filename):
    with open(filename) as f:
        lines = f.readlines()
    duration = float(lines[2].split()[2])
    samples = np.asarray(lines[6:], dtype=int)
    n=int(lines[4].split()[2])
    return samples, duration, n
samples=read(name)[0]
duration=read(name)[1]
n=read(name)[2]
plt.figure(figsize=(10,6))
plt.plot(samples)
plt.grid()
plt.show()