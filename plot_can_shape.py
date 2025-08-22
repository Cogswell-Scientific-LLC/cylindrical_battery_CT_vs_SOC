import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from scipy.optimize import minimize

from load import _preprocess


def get_xy_coords(s):
    s = s.replace("{", "[")
    s = s.replace("}", "]")
    pts = eval(s)
    x = np.array([i[0] for i in pts])
    y = np.array([i[1] for i in pts])
    return x, y


def get_polar_coords(x, y, x_center, y_center):
    x_r = x - x_center
    y_r = y - y_center
    r = np.sqrt(x_r**2 + y_r**2)
    theta = np.arctan2(y_r, x_r)

    df = pd.DataFrame({"x": x, "y": y, "r": r, "theta": theta})
    return df.sort_values("theta")


def RMSE(x, y, xp, yp):
    yp_interp = np.interp(x, xp, yp)
    return np.linalg.norm(y - yp_interp)/np.sqrt(len(y))


def f_optim(x_shft, y_shft):
    df = get_polar_coords(x, y, np.mean(x) + x_shft, np.mean(y) + y_shft)
    ref_df = get_polar_coords(x_ref, y_ref, np.mean(x_ref), np.mean(y_ref))

    return RMSE(df["theta"], df["r"], ref_df["theta"], ref_df["r"])


df = pd.read_csv("Data/2025-07-15 shape explorations/2025-07-15_50E_SOC_can_shape_data.csv")
_preprocess(df)
grp = df.groupby(["Type", "ID"])

cell_df = grp.get_group(("SDI", 397))
data_grp = cell_df.groupby("Dis")
chg_df = data_grp.get_group(False)

x_ref, y_ref = get_xy_coords(cell_df.loc[0, "shape_points"])
df = get_polar_coords(x_ref, y_ref, np.mean(x_ref), np.mean(y_ref))
x_ref = df["x"]
y_ref = df["y"]
image_file = "Data/2025-07-15 shape explorations/6438_SDI-0-SOC-397_z=35mm.png"
image = plt.imread(image_file)

fig, ax = plt.subplots(layout="constrained")
cmap = plt.colormaps["viridis"]
ax.imshow(image)
for idx, row_df in chg_df.iloc[[0, 9, -1]].iterrows():
    x, y = get_xy_coords(row_df["shape_points"])
    df = get_polar_coords(x, y, np.mean(x), np.mean(y))
    x = df["x"]
    y = df["y"]
    res = minimize(lambda x: f_optim(x[0], x[1]), x0=[0, 0])
    ux = (x - x_ref) - (np.mean(x) + res.x[0] - np.mean(x_ref))
    uy = (y - y_ref) - (np.mean(y) + res.x[1] - np.mean(y_ref))
    ax.scatter(x_ref + 10*ux, y_ref + 10*uy, color=cmap(row_df['SOC']/100))
plt.axis('equal')
ax.set_axis_off()
plt.savefig("SDI-397-10x-exaggeration.svg")

# # Before alignment optimization
# df_ref = get_polar_coords(x_ref, y_ref, np.mean(x_ref), np.mean(y_ref))
# df = get_polar_coords(x, y, np.mean(x), np.mean(y))
# fig, ax = plt.subplots()
# ax.plot(-df_ref["theta"]*180/np.pi, df_ref["r"], label="10% SOC")
# ax.plot(-df["theta"]*180/np.pi, df["r"], label="100% SOC")
# ax.set_xlabel("Theta (deg)")
# ax.set_ylabel("Radius (px)")
# plt.legend()

fig, ax = plt.subplots()
for idx, row_df in chg_df.iterrows():
    x, y = get_xy_coords(row_df["shape_points"])
    df = get_polar_coords(x, y, np.mean(x), np.mean(y))
    x = df["x"]
    y = df["y"]
    res = minimize(lambda x: f_optim(x[0], x[1]), x0=[0, 0])
    df = get_polar_coords(x, y, np.mean(x) + res.x[0], np.mean(y) + res.x[1])
    ax.plot(-df["theta"]*180/np.pi, 16.4e-3*df["r"], color=cmap(row_df['SOC']/100))
ax.set_xlabel("Theta (deg)")
ax.set_ylabel("Radius (mm)")
fig.colorbar(plt.cm.ScalarMappable(norm=Normalize(0, 100), cmap=cmap), ax=ax, label="SOC (%)")
plt.tight_layout()
plt.savefig("SDI-397-polar-optimized.svg")
