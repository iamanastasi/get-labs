import matplotlib.pyplot as plt
import numpy as np
import sys

name1 = sys.argv[1]               # имя файла без .txt   # секунд
name2 = sys.argv[2]
name3 = sys.argv[3]
name4 = sys.argv[4]
def read(filename):
    with open(filename) as f:
        lines = f.readlines()
    duration = float(lines[2].split()[2])
    samples = np.asarray(lines[6:], dtype=int)
    n=int(lines[4].split()[2])
    return samples, duration, n
samples1=read(name1)[0]
samples2=read(name2)[0]
samples3=read(name3)[0]
samples4=read(name4)[0]
average1=np.mean(samples1)
average2=np.mean(samples2)
average3=np.mean(samples3)
average4=np.mean(samples4)
print(" 40 %.2f"% average1)
print(" 80 %.2f"% average2)
print(" 120 %.2f"% average3)
print(" 160 %.2f"% average4)

adc = [average1, average2, average3, average4]
pressure = [40, 80, 120, 160]

k, b = np.polyfit(adc, pressure, 1)      # P = k·N + b
values = np.polyval([k, b], adc)     # все отсчёты → давление
coefs, cov = np.polyfit(adc, pressure, 1, cov=True)
errors = np.sqrt(np.diag(cov))
dk, db = np.sqrt(np.diag(cov))

print(k, " ", b," ", errors)

x_line = np.linspace(min(adc) * 0.9, max(adc) * 1.1, 100)
y_line = np.polyval([k, b], x_line)
plt.figure(figsize=(8, 5))

# 1. Экспериментальные точки
plt.scatter(adc, pressure,s=20, color='red', label='Экспериментальные данные', zorder=5, )

label_fit = f' P = ({k:.3f} ± {dk:.3f})·N + ({b:.0f} ± {db:.0f})[мм.рт.ст.]'
plt.plot(x_line, y_line, color='blue', label=label_fit)

plt.xlabel('Показания АЦП (N), отсчёты')
plt.ylabel('Давление (P), мм рт. ст.')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.show()
