from pathlib import Path
from read_spe import read_spe
import matplotlib.pyplot as plt
import numpy as np

#from spyral_utils.plot import Histogrammer 
#grammer = Histogrammer()
print("Imports complete.")

voltages = list(range(335, 386, 5))

fig, axes = plt.subplots(3, 4, figsize=(20, 9))

for ax, voltage in zip(axes.flat, voltages):

    path = Path("inside_box") / f"{voltage}v_05us_200gain.Spe"

    counts = read_spe(path)

    channels = np.arange(len(counts))

    ax.stairs(counts, edges=np.arange(len(counts) + 1), label=f"N = {sum(counts)}")

    ax.set_title(f"{voltage} V")
    #ax.set_xlabel("Channel")
    #ax.set_ylabel("Counts")
    ax.set_ylim(-10, 35000)
    ax.set_xlim(-10, 250)
    ax.legend()

plt.show()





