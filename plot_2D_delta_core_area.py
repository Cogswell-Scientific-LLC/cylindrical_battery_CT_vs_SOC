import numpy as np
import matplotlib.pyplot as plt

from load import load_and_preprocess

df = load_and_preprocess()
grp = df.groupby(["Type", "ID"])

cell_df = grp.get_group(("EVE", 175))
data_grp = cell_df.groupby(["name", "Dis"])
dch_df = data_grp.get_group(("Core area", True)).sort_values(["SOC", "position"])
chg_df = data_grp.get_group(("Core area", False)).sort_values(["SOC", "position"])
chg_df = chg_df[chg_df["SOC"] <= 95]

Nx = len(dch_df["SOC"].unique())
Ny = len(dch_df["position"].unique())
X = np.reshape(dch_df["SOC"], (Nx, Ny))
Y = np.reshape(dch_df["position"], (Nx, Ny))
Z_chg = np.reshape(chg_df["value"], (Nx, Ny))
Z_dch = np.reshape(dch_df["value"], (Nx, Ny))

fig, ax = plt.subplots()
pos = ax.pcolormesh(X, Y, Z_chg - Z_dch, cmap="plasma", edgecolor="face")
ax.set_title(r"$\Delta$ core area (charge - discharge)")
ax.set_xlabel("SOC")
ax.set_ylabel("Position (mm)")
cb = fig.colorbar(pos)
cb.set_label(r"$\Delta$ core area (mm$^2)$")
plt.tight_layout()
plt.savefig("EVE-175-delta_core_area.svg")
