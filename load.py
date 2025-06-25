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
    df["cell_sn"] = cell_sn

    _preprocess(df)
    return df


def load_and_preprocess_axial():
    df = pd.read_csv("Data/glimpse_inspection_data_2025-04-19-141433.csv")
    df = df.loc[:, ["metric", "sn", "mean", "median", "min", "max"]]
    df.rename(columns={"sn": "cell_sn"}, inplace=True)
    _preprocess(df)

    # Remove HAKADI
    df = df[df["Type"] != "HAKADI"]

    return df


def _preprocess(df):
    # Split on dashes
    cell_sn_tuple = df["cell_sn"].apply(lambda x: x.split("-"))

    # Define new fields
    df["Type"] = cell_sn_tuple.apply(lambda x: x[0])
    df["ID"] = cell_sn_tuple.apply(lambda x: x[-1]).astype(int)
    df["SOC"] = cell_sn_tuple.apply(lambda x: x[1]).astype(int)
    df["Dis"] = cell_sn_tuple.apply(lambda x: x[2] == 'Dis')

    # SDI and HAKADI cells begin charging at SOC 10
    mask = (df["Type"].isin(["SDI", "HAKADI"])) & (df["Dis"] == False)
    df.loc[mask, "SOC"] += 10

    # Discharge SOC needs to be switched to 100-SOC
    df["SOC"] = df["SOC"].where(df["Dis"]==False, 100-df["SOC"])


def load_echem(type, id):
    # Mapping from portal id to cycling id
    id_map = {
        175: 175,
        176: 176,
        10: 173,
        11: 174,
        397: 177,
        398: 178,
    }
    files = glob.glob("Data/SOC study echem/**/*.xlsx")
    for f in files:
        m = re.match(".*(EVE|HAKADI|SDI).*CEL0([0-9]+)", f)
        if type == m[1] and id_map[id] == int(m[2]):
            return pd.read_excel(f, sheet_name="record")
