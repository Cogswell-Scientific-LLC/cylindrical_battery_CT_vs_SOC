

def plot_mean_vs_SOC(cell_df, ax, feature="Core area"):
    data_df = cell_df.groupby(["name", "Dis", "SOC"])["value"].mean()

    dchg_df = data_df.loc[(feature, True)].sort_index(ascending=False)
    chg_df = data_df.loc[(feature, False)].sort_index()

    ax.plot(chg_df.index, chg_df, ".-", label="Charge")
    ax.plot(dchg_df.index, dchg_df, ".-", label="Discharge")

    ax.set_xlabel("SOC (%)")
    ax.set_ylabel(feature_to_label(feature))


def plot_vs_SOC(cell_df, ax, feature="Core area", position=32):
    data_grp = cell_df.groupby(["name", "position"])
    data_df = data_grp.get_group((feature, position))

    dchg_df = data_df[data_df["Dis"]].sort_values("SOC", ascending=False)
    chg_df = data_df[data_df["Dis"] == False].sort_values("SOC")

    ax.plot(chg_df["SOC"], chg_df["value"], ".-", label="Charge")
    ax.plot(dchg_df["SOC"], dchg_df["value"], ".-", label="Discharge")
    ax.set_xlabel("SOC (%)")
    ax.set_ylabel(feature_to_label(feature))
    ax.legend()


def plot_vs_position(cell_df, ax, feature="Core area", SOC=50):
    data_grp = cell_df.groupby(["name", "SOC"])
    data_df = data_grp.get_group((feature, SOC))

    dchg_df = data_df[data_df["Dis"]].sort_values("position")
    chg_df = data_df[data_df["Dis"] == False].sort_values("position")

    ax.plot(chg_df["position"], chg_df["value"], ".-", label="Charge")
    ax.plot(dchg_df["position"], dchg_df["value"], ".-", label="Discharge")
    ax.set_xlabel("Position (mm)")
    ax.set_ylabel(feature_to_label(feature))
    ax.legend()


def make_monotonic_increasing(x):
    dx = x.diff()
    return dx.where(dx > 0, 0).cumsum()


def plot_V_vs_capacity(df, ax):
    capacity = make_monotonic_increasing(df["Capacity(Ah)"])
    voltage = df["Voltage(V)"]
    mask = voltage > 2

    ax.plot(capacity[mask], voltage[mask])
    ax.set_xlabel("Capacity (Ah)")
    ax.set_ylabel("Voltage (V)")


def common_ylim(axs):
    """
    Set ylim for a list of axes to be the min and max of all the axes.
    """
    min, max = axs[0].get_ylim()
    for ax in axs[1:]:
        ylim = ax.get_ylim()
        if ylim[0] < min:
            min = ylim[0]
        if ylim[1] > max:
            max = ylim[1]

    for ax in axs:
        ax.set_ylim((min, max))


def feature_to_label(feature):
    label_dict = {
        "Mean can inner diameter (ID)": "Mean can inner diameter (mm)",
        "Mean can outer diameter (OD)": "Mean can outer diameter (mm)",
        "Core area": r"Core area (mm$^2$)",
        "can eccentricity": "Can eccentricity (%)",
        "can denting max": "Can denting max",
        "core_concentricity": "Core concentricity",
    }

    try:
        return label_dict[feature]
    except KeyError:
        return feature
