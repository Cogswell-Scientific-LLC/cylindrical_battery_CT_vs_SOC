import matplotlib.pyplot as plt

from load import load_and_preprocess
from plots import plot_vs_SOC, plot_vs_position, common_ylim, feature_to_label

df = load_and_preprocess()

# Exclude core_effective_diameter
df = df[df["name"] != "core_effective_diameter"]

grp = df.groupby(["Type", "ID"])

rows = len(grp.groups.keys())
cols = len(df["name"].unique())

i, j = (0, 0)
fig, ax = plt.subplots(rows, cols, figsize=(0.6*6.4*cols, 0.6*4.8*rows))
for k, grp_df in df.groupby(["Type", "ID"]):
    for f in grp_df["name"].unique():
        plot_vs_SOC(grp_df, ax[i][j], feature=f, position=32)
        if i < rows-1:
            ax[i][j].set_xlabel("")
        ax[i][j].set_ylabel("")
        if i == 0:
            ax[i][j].set_title(feature_to_label(f), size="x-large")
        if j == 0:
            ax[i][j].set_ylabel(f"{k[0]}-{k[1]}", rotation="horizontal", ha="right", size="x-large")
        j = j + 1
    i = i + 1
    j = 0

# Set standard ylim
for j in range(cols):
    for i in [0, 2, 4]:
        common_ylim([ax[i][j], ax[i+1][j]])

plt.tight_layout()
plt.savefig("grid_plot_vs_SOC.svg")
plt.close()

i, j = (0, 0)
fig, ax = plt.subplots(rows, cols, figsize=(0.6*6.4*cols, 0.6*4.8*rows))
for k, grp_df in df.groupby(["Type", "ID"]):
    for f in grp_df["name"].unique():
        plot_vs_position(grp_df, ax[i][j], feature=f, SOC=50)
        if i < rows-1:
            ax[i][j].set_xlabel("")
        ax[i][j].set_ylabel("")
        if i == 0:
            ax[i][j].set_title(feature_to_label(f), size="x-large")
        if j == 0:
            ax[i][j].set_ylabel(f"{k[0]}-{k[1]}", rotation="horizontal", ha="right", size="x-large")
        j = j + 1
    i = i + 1
    j = 0

# Set standard ylim
for j in range(cols):
    for i in [0, 2, 4]:
        common_ylim([ax[i][j], ax[i+1][j]])

plt.tight_layout()
plt.savefig("grid_plot_vs_position.svg")
plt.close()
