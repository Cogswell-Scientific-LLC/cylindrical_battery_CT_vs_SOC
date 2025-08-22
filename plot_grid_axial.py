import matplotlib.pyplot as plt
from load import load_and_preprocess_axial

df = load_and_preprocess_axial()
grp = df.groupby(["Type", "ID"])

rows = len(grp.groups.keys())
cols = len(df["metric"].unique())


def plot_axial_vs_SOC(cell_df, ax, feature, quantity="mean"):
    data_grp = cell_df.groupby("metric")
    data_df = data_grp.get_group(feature)

    dchg_df = data_df[data_df["Dis"]].sort_values("SOC", ascending=False)
    chg_df = data_df[data_df["Dis"] == False].sort_values("SOC")

    ax.plot(chg_df["SOC"], chg_df[quantity], ".-", label="Charge")
    ax.plot(dchg_df["SOC"], dchg_df[quantity], ".-", label="Discharge")
    ax.set_xlabel("SOC (%)")
    ax.set_ylabel(feature)
    ax.legend()


for q in ["mean", "median", "min", "max"]:
    i, j = (0, 0)
    fig, ax = plt.subplots(rows, cols, figsize=(0.6*6.4*cols, 0.6*4.8*rows))
    for k, grp_df in df.groupby(["Type", "ID"]):
        for f in grp_df["metric"].unique():
            plot_axial_vs_SOC(grp_df, ax[i][j], feature=f, quantity=q)
            if i < rows-1:
                ax[i][j].set_xlabel("")
            ax[i][j].set_ylabel("")
            if i == 0:
                ax[i][j].set_title(f, size="x-large")
            if j == 0:
                ax[i][j].set_ylabel(f"{k[0]}-{k[1]}", rotation="horizontal", ha="right", size="x-large")
            j = j + 1
        i = i + 1
        j = 0

    # Adjust ylim
    for j in range(cols):
        for i in range(rows):
            ymin, ymax = ax[i][j].get_ylim()
            if j == cols-1:
                ax[i][j].set_ylim(ymin - 0.1, ymax + 0.1)
            else:
                ax[i][j].set_ylim(0.99*ymin, 1.01*ymax)

    plt.tight_layout()
    plt.savefig(f"grid_plot_axial_{q}_vs_SOC.svg")
    plt.close()
