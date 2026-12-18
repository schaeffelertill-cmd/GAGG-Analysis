
import numpy as np
import matplotlib.pyplot as plt

from read_spe import read_spe
from scipy.optimize import minimize
from scipy.special import erfc

print("Imports complete.")

def gaussian(x, A, mu, sigma):
    return A * np.exp(-(x - mu)**2/(2*sigma**2))

def exponential(x, A, b, c):
    return A * np.exp(b*(x-c))

def compton_edge(x, A, c, sigma):
    return 0.5 * A * erfc(
        (x - c) / (np.sqrt(2) * sigma)
    )

v = 340

path = f"inside_box/{v}v_05us_200gain.Spe"
counts = read_spe(path)

bin_start = 26
bin_end = 160 

counts = counts[bin_start:bin_end]
err = [max(1, np.sqrt(c)) for c in counts]

bins = np.arange(bin_start, bin_end + 1)
bin_centers = 0.5 * (bins[:-1] + bins[1:])

a1 = 5500
m1 = 70.5
s1 = 1

a2 = 4263
m2 = 78
s2 = 1

a3 = 2000
m3 = 90.3
s3 = 1

a4 = 1580
m4 = 99.8
s4 = 1

eA = 20000
eb = -15

ac = 5500
cc = 60
sc = 2


def chi2(params):
    a1, m1, s1, a2, m2, s2, \
    a3, m3, s3, a4, m4, s4, \
    eA, eb, ac, cc, sc = params

    g1 = gaussian(bin_centers, a1, m1, s1)
    g2 = gaussian(bin_centers, a2, m2, s2)
    g3 = gaussian(bin_centers, a3, m3, s3)
    g4 = gaussian(bin_centers, a4, m4, s4)

    exp = exponential(bin_centers, eA, eb, bin_start)

    compton = compton_edge(bin_centers, ac, cc, sc)

    fit = g1 + g2 + g3 + g4 + exp + compton

    return np.sum(((counts - fit) / err)**2)

p0 = [
        a1, 
        m1,
        s1,
        a2, 
        m2, 
        s2,
        a3, 
        m3, 
        s3, 
        a4, 
        m4, 
        s4,
        eA, 
        eb,
        ac, 
        cc, 
        sc
        ]

result = minimize(
        chi2, 
        p0, 
        method = "L-BFGS-B", 

        bounds = [
            (0, None),
            (m1 - 0.2, m1 + 0.2),
            (0, 3.2),
            (0, None),
            (m2 - 0.2, m2 + 0.2),
            (0, 3), 
            (0, None), 
            (m3 - 0.2, m3 + 0.2),
            (0, 4),
            (0, None),
            (m4 - 0.2, m4 + 0.2), 
            (0, 4),
            (0, 20000), # Amplitude of the exponential decay
            (None,-1), # Decay Constant
            (0, None),       # Compton amplitude
            (58, 62),        # Compton edge position
            (0.1, 10),       # Edge broadening

            ]
        )

a1, m1, s1, a2, m2, s2, a3, m3, s3, a4, m4, s4, eA, eb, ac, cc, sc = result.x
print(result.x)
chi2_min = chi2(result.x)

fig, ax = plt.subplots(1, 1, figsize=(6, 8))
ax.errorbar(bin_centers, counts,
            yerr = err,
            label = f"N = {sum(counts)}",
            color = "black", 
            fmt = 'o',
            markersize = 3,
            capsize=2, 
            )

x_smooth = np.linspace(bin_start, bin_end, 1000)
g1 = gaussian(x_smooth, a1, m1, s1)
g2 = gaussian(x_smooth, a2, m2, s2)
g3 = gaussian(x_smooth, a3, m3, s3)
g4 = gaussian(x_smooth, a4, m4, s4)
exp = exponential(x_smooth, eA, eb, bin_start)
compton = compton_edge(x_smooth, ac, cc, sc)
fit = g1 + g2 + g3 + g4 + exp + compton
ax.plot(x_smooth, fit, label = f"chi2 = {chi2_min:.2}")
ax.plot(x_smooth, g1, label = "g1", linestyle = "--")
ax.plot(x_smooth, g2, label = "g2", linestyle = "--")
ax.plot(x_smooth, g3, label = "g3", linestyle = "--")
ax.plot(x_smooth, g4, label = "g4", linestyle = "--")
ax.plot(x_smooth, exp, label = "exp", linestyle = "--")
ax.plot(x_smooth, compton,
        label="Compton edge",
        linestyle="--")
ax.set_title(f"{v} V")
ax.legend()
plt.show()

