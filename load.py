import glob
import re
import pandas as pd


def load_and_preprocess():
    df = pd.read_csv("Data/20241018_Jinhong_SOC_data.csv")

    # replace "HAKADI-11-0-SOC"
    cell_sn = df["cell_sn"].replace({"HAKADI-11-0-SOC": "HAKADI-0-SOC-11"})

    # swap EVE-95-Dis-SOC-176 and EVE-95-Dis-SOC-175
    cell_sn = cell_sn.replace("EVE-95-Dis-SOC-175", "EVE-95-Dis-SOC-175-old")
    cell_sn = cell_sn.replace("EVE-95-Dis-SOC-176", "EVE-95-Dis-SOC-175")
    cell_sn = cell_sn.replace("EVE-95-Dis-SOC-175-old", "EVE-95-Dis-SOC-176")

    # Split on dashes
    cell_sn_tuple = cell_sn.apply(lambda x: x.split("-"))

    # Define new fields
    df["Type"] = cell_sn_tuple.apply(lambda x: x[0])
    df["ID"] = cell_sn_tuple.apply(lambda x: x[-1]).astype(int)
    df["SOC"] = cell_sn_tuple.apply(lambda x: x[1]).astype(int)
    df["Dis"] = cell_sn_tuple.apply(lambda x: x[2] == 'Dis')

    return df


def load_echem(type, id):
    files = glob.glob("Data/SOC study echem/**/*.xlsx")
    for f in files:
        m = re.match(".*(EVE|HAKADI|SDI).*CEL0([0-9]+)", f)
        if type == m[1] and id == int(m[2]):
            return pd.read_excel(f, sheet_name="record")
