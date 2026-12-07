import os
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

df = pd.read_csv("demografia.csv", sep=",", decimal=".",
                 na_values=["NA", "n/a", "NaN", "."])
df["KRAJE"] = df["KRAJE"].str.strip()

# Zad. 3: najwiekszy przyrost we wszystkich latach
dane = df.drop(columns="KRAJE")

najwiekszy = dane.max().max()            # najwieksza wartosc w calej tabeli
rok = dane.max().idxmax()                # kolumna (rok) z ta wartoscia
indeks_wiersza = dane[rok].idxmax()      # wiersz z maksimum w tej kolumnie
kraj = df.loc[indeks_wiersza, "KRAJE"]

print(f"Najwiekszy przyrost: {najwiekszy}")
print(f"Rok: {rok}")
print(f"Kraj: {kraj}")
