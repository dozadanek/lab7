import os
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

df = pd.read_csv("demografia.csv", sep=",", decimal=".",
                 na_values=["NA", "n/a", "NaN", "."])
df["KRAJE"] = df["KRAJE"].str.strip()

# Zad. 2: kraj z najwiekszym przyrostem w 2022 r.
indeks = df["2022"].idxmax(skipna=True)
print(f"Kraj: {df.loc[indeks, 'KRAJE']}, przyrost: {df.loc[indeks, '2022']}")
