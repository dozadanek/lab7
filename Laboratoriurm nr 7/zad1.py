import os
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Zad. 1: wczytanie i wyswietlenie pliku
df = pd.read_csv(
    "demografia.csv",
    sep=",",
    decimal=".",
    na_values=["NA", "n/a", "NaN", "."],
)
df["KRAJE"] = df["KRAJE"].str.strip()   # usuwa zbedne spacje z nazw krajow

print(df)
