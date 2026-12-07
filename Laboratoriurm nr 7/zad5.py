import os
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

studenci = pd.DataFrame({
    "Nr_albumu": [1, 2, 3, 4, 5],
    "Imie": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
    "Wiek": [22, 21, 24, 23, 25],
})
print(studenci)

# a) ocena wieksza niz 4
print("\na)")
print(studenci[studenci["Ocena"] > 4])

# b) sortowanie wg wieku
print("\nb)")
print(studenci.sort_values("Wiek"))

# c) sredni wiek w grupach wg oceny
print("\nc)")
print(studenci.groupby("Ocena")["Wiek"].mean())

# d) protokol z poprawy + polaczenie po kluczu Nr_albumu
poprawa = pd.DataFrame({"Nr_albumu": [2, 5], "Ocena_poprawa": [3.5, 3.0]})
wynik = pd.merge(studenci, poprawa, on="Nr_albumu", how="left")
print("\nd)")
print(wynik)

# e) zapis do CSV
studenci.to_csv("studenci.csv", index=False, sep=";", encoding="utf-8")

# f) wczytanie i sprawdzenie
wczytane = pd.read_csv("studenci.csv", sep=";", encoding="utf-8")
print("\nf)")
print(wczytane)
wczytane.info()
print("Zgodne z oryginalem:", wczytane.equals(studenci))

# g) dodanie nowego studenta
nowy = pd.DataFrame({"Nr_albumu": [6], "Imie": ["Ewa"], "Nazwisko": ["Lis"],
                     "Ocena": [5.0], "Wiek": [22]})
studenci = pd.concat([studenci, nowy], ignore_index=True)
print("\ng)")
print(studenci)

# h) unikalne oceny
print("\nh)")
print(studenci["Ocena"].unique())

# i) ilu studentow ma ocene 5
print("\ni)")
print((studenci["Ocena"] == 5.0).sum())
