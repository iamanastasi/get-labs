# python3 bloodMeasure.py "40 mmHg" 10
import sys
import time
import mcp3021_driver as driver
import numpy as np

name = sys.argv[1]               # имя файла без .txt
duration = float(sys.argv[2])    # секунд

samples = []

# создать объект АЦП
i2c = driver.MCP3021(dynamic_range=5)

try:
    start = time.time()
    while time.time() - start < duration:
        samples.append(i2c.get_number())
    finish = time.time()
finally:
    # освободить шину
    i2c.deinit()


freq = len(samples) / (finish - start)
print("Отсчётов: %d, частота %.0f Гц" % (len(samples), freq))

def save(samples, start, finish, filename):
    with open(filename, "w") as outfile:
        outfile.write("- Blood Lab\n")
        outfile.write("- Date: {}\n".format(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(start))))
        outfile.write("- Duration: {:.2f} s\n\n".format(finish - start))
        outfile.write(" -Число отсчетов {}\n".format(len(samples)))
        outfile.write(" частота{}\n".format(freq))
        np.savetxt(outfile, np.array(samples), fmt="%d")

def read(filename):
    with open(filename) as f:
        lines = f.readlines()
    duration = float(lines[2].split()[2])
    samples = np.asarray(lines[4:], dtype=int)
    return samples, duration, len(samples)
save(samples, start, finish, name)