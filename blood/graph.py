import matplotlib.pyplot as plt
import numpy as np
import sys

name = sys.argv[1]               # имя файла без .txt   # секунд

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
print(duration, ' ',n)
plt.figure(figsize=(10,6))
plt.plot(samples)
plt.show()