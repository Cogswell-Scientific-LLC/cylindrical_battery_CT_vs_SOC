import matplotlib.pyplot as plt

from load import load_and_preprocess
from plots import plot_vs_SOC

df = load_and_preprocess()

grp = df.groupby(["Type", "ID"])


def grayscale(ax):
    ax.get_lines()[0].set_color("Black")
    ax.get_lines()[1].set_color("Gray")
    ax.legend()


def core_area_axes(ax):
    min, max = ax.get_ylim()
    ax.set_ylim((0.9975*min, max*1.0025))


rows = 3
cols = 2
fig, ax = plt.subplots(rows, cols, figsize=(0.6*6.4*cols, 0.6*4.8*rows))

cell_df = grp.get_group(("EVE", 175))
plot_vs_SOC(cell_df, ax[0][0], feature="Core area", position=32)
core_area_axes(ax[0][0])
plot_vs_SOC(cell_df, ax[0][1], feature="can eccentricity", position=32)
grayscale(ax[0][1])
ax[0][1].set_ylim(98, 100)

cell_df = grp.get_group(("SDI", 397))
plot_vs_SOC(cell_df, ax[1][0], feature="Core area", position=32)
core_area_axes(ax[1][0])
grayscale(ax[1][0])
plot_vs_SOC(cell_df, ax[1][1], feature="can eccentricity", position=32)
ax[1][1].set_ylim(top=100)

cell_df = grp.get_group(("HAKADI", 10))
plot_vs_SOC(cell_df, ax[2][0], feature="Core area", position=32)
core_area_axes(ax[2][0])
grayscale(ax[2][0])
plot_vs_SOC(cell_df, ax[2][1], feature="can eccentricity", position=32)
grayscale(ax[2][1])
ax[2][1].set_ylim(99, 100)

plt.tight_layout()
plt.savefig("grid_summary_vs_SOC.svg")
