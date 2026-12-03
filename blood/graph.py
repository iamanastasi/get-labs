import matplotlib.pyplot as plt
import numpy as np
import sys
from pathlib import Path
from scipy.signal import find_peaks

output_dir = Path(r"D:\Repositories\light\blood\plot")  # или полный путь, например Path(r"C:\Users\Name\Desktop\Graphs")
output_dir.mkdir(parents=True, exist_ok=True)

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
print(duration, ' ',n)
calibr=samples*k+b
t=range(n)
plt.figure(figsize=(10,6))
time = np.linspace(0, duration, n)       # время, с
rate = n / duration                      # отсчётов в секунду
window = int(rate * 0.05)                    # сглаживание по 50 мс
p = np.convolve(calibr, np.ones(window) / window, mode="same")
plt.plot(time, p)
plt.ylabel('Давление в манжете [мм.рт.ст.]')
plt.xlabel('Время, с')
plt.title('Наташа')
plt.xlim(5, 30)

plt.grid()
file_path = output_dir / "natasha_press.png"
plt.savefig(file_path, dpi=300, bbox_inches="tight")
plt.show()


window = int(rate * 1.5)
trend = np.convolve(p, np.ones(window) / window, mode="same")
osc = p - trend                              # пульсации
plt.figure(figsize=(10,6))
from scipy.signal import find_peaks
peaks, _ = find_peaks(osc, distance=0.4 * rate, prominence=0.3)
plt.plot(time, osc, label= 'Пульсации')
plt.plot(time[peaks], osc[peaks], "r.", label='Пики')
plt.xlim(10, 20)
plt.ylim(-2, 2)
plt.ylabel('Изменение давления в манжете [мм.рт.ст.]')
plt.xlabel('Время, с')
plt.title('Наташа')
plt.title('Пульсации давления, участок 10-20 с')
plt.grid()
file_path = output_dir / "natasha_pulse.png"
plt.savefig(file_path, dpi=300, bbox_inches="tight")
plt.show()

inside = peaks[(time[peaks] > 10) & (time[peaks] < 20)]
pulse = (len(inside) - 1) * 60 / (time[inside[-1]] - time[inside[0]])
print(pulse)