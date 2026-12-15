from pathlib import Path
from read_spe import read_spe
import matplotlib.pyplot as plt
import numpy as np

#from spyral_utils.plot import Histogrammer 
#grammer = Histogrammer()
print("Imports complete.")

voltages = [360, 365, 370, 380, 385, 400]

fig, axes = plt.subplots(2, 3, figsize=(15, 9))

for ax, voltage in zip(axes.flat, voltages):

    path = f"mca_output/res_a1_{voltage}v.Spe"

    counts = read_spe(path)

    channels = np.arange(len(counts))

    ax.stairs(counts, edges=np.arange(len(counts) + 1), label=f"N = {sum(counts)}")

    ax.set_title(f"{voltage} V")
    #ax.set_xlabel("Channel")
    #ax.set_ylabel("Counts")
    ax.set_ylim(-10,30000)
    ax.set_xlim(-10, 200)
    ax.legend()

plt.show()

