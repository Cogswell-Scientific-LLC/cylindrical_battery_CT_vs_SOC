import pandas as pd


def load_and_preprocess():
    df = pd.read_csv("Data/20241018_Jinhong_SOC_data.csv")

    # replace "HAKADI-11-0-SOC"
    cell_sn = df["cell_sn"].replace({"HAKADI-11-0-SOC": "HAKADI-0-SOC-11"})

    # Split on dashes
    cell_sn_tuple = cell_sn.apply(lambda x: x.split("-"))

    # Define new fields
    df["Type"] = cell_sn_tuple.apply(lambda x: x[0])
    df["ID"] = cell_sn_tuple.apply(lambda x: x[-1]).astype(int)
    df["SOC"] = cell_sn_tuple.apply(lambda x: x[1]).astype(int)
    df["Dis"] = cell_sn_tuple.apply(lambda x: x[2] == 'Dis')

    return df
