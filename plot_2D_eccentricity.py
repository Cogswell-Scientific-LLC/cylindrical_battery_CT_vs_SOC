import pandas as pd
import matplotlib.pyplot as plt

from load import load_and_preprocess, load_echem
from plots import plot_V_vs_capacity

df = load_and_preprocess()
grp = df.groupby(["Type", "ID"])

df = load_echem("SDI", 397)
df = df[(df["Cycle Index"] == 2)]

cell_df = grp.get_group(("SDI", 397))
data_grp = cell_df.groupby(["name", "Dis"])

chg_data_df = data_grp.get_group(("can eccentricity", False)).sort_values(["SOC", "position"])
X_chg = chg_data_df["SOC"]
Y_chg = chg_data_df["position"]
Z_chg = chg_data_df["value"]

dch_data_df = data_grp.get_group(("can eccentricity", True)).sort_values(["SOC", "position"])
X_dch = dch_data_df["SOC"]
Y_dch = dch_data_df["position"]
Z_dch = dch_data_df["value"]

X = pd.concat([X_chg, 200 - X_dch])
Y = pd.concat([Y_chg, Y_dch])
Z = pd.concat([Z_chg, Z_dch])

plt.rcParams['axes.xmargin'] = 0.01
fig, ax = plt.subplots(2, 1, height_ratios=[0.4, 0.6], layout="constrained")
plot_V_vs_capacity(df, ax[0])
ax[0].set_title("Can eccentricity during cycling")
ax[0].set_xticks([])
ax[0].set_xlabel("")

cnt = ax[1].tricontourf(X, Y, Z, levels=50)
cnt.set_edgecolor("face")
ax[1].set_ylim(top=61)
ax[1].set_xlabel("SOC (%)")
ax[1].set_ylabel("Position (mm)")

# Set tick labels on the x-axis
xticklabels = []
for t in ax[1].get_xticklabels():
    val = int(t.get_text())
    t.set_text(str(val if val < 100 else 200-val))
    xticklabels.append(t)
ax[1].set_xticklabels(xticklabels)

cb = fig.colorbar(cnt, ax=ax[1], location="right", format="{x:.1f}")
cb.set_label("Can eccentricity (%)")

plt.savefig("SDI-397-2D_can_eccentricity.svg")
