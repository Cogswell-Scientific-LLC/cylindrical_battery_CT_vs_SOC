import pandas as pd
import matplotlib.pyplot as plt

from load import load_and_preprocess

df = load_and_preprocess()
grp = df.groupby(["Type", "ID"])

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

fig, ax = plt.subplots()
cnt = ax.tricontourf(X, Y, Z, levels=50)
cnt.set_edgecolor("face")
ax.set_ylim(top=61)
ax.set_title("SDI-397 can eccentricity during charge")
ax.set_xlabel("SOC")
ax.set_ylabel("Position (mm)")

# Set tick labels on the x-axis
xticklabels = []
for t in ax.get_xticklabels():
    val = int(t.get_text())
    t.set_text(str(val if val < 100 else 200-val))
    xticklabels.append(t)
ax.set_xticklabels(xticklabels)

cb = fig.colorbar(cnt)
cb.set_label("Can eccentricity")
plt.tight_layout()
plt.savefig("SDI-397-2D_can_eccentricity.svg")
