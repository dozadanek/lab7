import os
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

pracownicy = pd.DataFrame({
    "Numer_id": [1, 2, 3, 4, 5],
    "Imie": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"],
    "Wiek": [35, 28, 40, 30, 45],
    "Pensja": [8000, 4500, 6000, 5500, 7000],
})
print(pracownicy)

# a) pensja > 5000
print("\na)")
print(pracownicy[pracownicy["Pensja"] > 5000])

# b) sortowanie wg wieku
print("\nb)")
print(pracownicy.sort_values("Wiek"))

# c) srednia pensja wg stanowiska
print("\nc)")
print(pracownicy.groupby("Stanowisko")["Pensja"].mean())

# d) ramka z awansami + polaczenie po kluczu Numer_id
awanse = pd.DataFrame({
    "Numer_id": [2, 4],
    "Nowe_stanowisko": ["Senior Programista", "Lider Zespołu"],
    "Nowa_pensja": [6500, 7500],
})
polaczone = pd.merge(pracownicy, awanse, on="Numer_id", how="left")
print("\nd)")
print(polaczone.to_string())

# e) zapis do CSV
pracownicy.to_csv("pracownicy.csv", index=False, sep=";", encoding="utf-8")

# f) wczytanie i sprawdzenie
wczytane = pd.read_csv("pracownicy.csv", sep=";", encoding="utf-8")
print("\nf)")
print(wczytane)
wczytane.info()
print("Zgodne z oryginalem:", wczytane.equals(pracownicy))
