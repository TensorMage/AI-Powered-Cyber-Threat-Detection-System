import pandas as pd
import numpy as np
import glob
import os

def load_dataset(data_path):
    csv_files=glob.glob(os.path.join(data_path,"*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in the directory: {data_path}")
    dataframes=[]
    for file in csv_files:
        print(f"Loading file:{os.path.basename(file)}")
        df=pd.read_csv(file,encoding='cp1252',low_memory=False)
        dataframes.append(df)
    combined_df=pd.concat(dataframes,ignore_index=True)
    return combined_df

def clean_dataset(df):
    df.columns=df.columns.str.strip()
    df.replace([np.inf,-np.inf],np.nan,inplace=True)
    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)
    if "Destination Port" in df.columns:
        df.drop(columns=["Destination Port"],inplace=True)
    numeric_cols = df.select_dtypes(include=["float64"]).columns
    df[numeric_cols] = df[numeric_cols].astype("float32")
    print("Final Shape:",df.shape)
    return 

def map_attack_labels(df):
    label_mapping = {
        "BENIGN": "BENIGN",

        "DoS Hulk": "DoS",
        "DoS GoldenEye": "DoS",
        "DoS slowloris": "DoS",
        "DoS Slowhttptest": "DoS",

        "DDoS": "DDoS",
        "PortScan": "PortScan",

        "FTP-Patator": "BruteForce",
        "SSH-Patator": "BruteForce",

        "Web Attack ï¿½ Brute Force": "WebAttack",
        "Web Attack ï¿½ XSS": "WebAttack",
        "Web Attack ï¿½ Sql Injection": "WebAttack",

        "Bot": "Bot",
        "Infiltration": "Infiltration",
        "Heartbleed": "OtherRare"
    }

    df["Label"] = df["Label"].map(label_mapping)

    if df["Label"].isna().any():
        raise ValueError("Some attack labels were not mapped!")

    return df