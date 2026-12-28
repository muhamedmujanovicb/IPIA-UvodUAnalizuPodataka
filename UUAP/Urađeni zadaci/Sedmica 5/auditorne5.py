import pandas as pd
from pathlib import Path

# CSV se učitava iz istog foldera u kojem je ovaj fajl,
# pa skripta radi bez obzira odakle je pokrenemo.
folder = Path(__file__).parent
df = pd.read_csv(folder / "Sleep_health_and_lifestyle_dataset.csv")


# ---------- Zadatak 1: učitavanje ----------
print("===== ZADATAK 1 =====")
print(df.head())
print()
df.info()  # info() sam ispisuje, ne treba print()

redovi, kolone = df.shape
print("\nBroj redova:", redovi)
print("Broj kolona:", kolone)

numericke = df.select_dtypes(include="number").columns.tolist()
tekstualne = df.select_dtypes(exclude="number").columns.tolist()
print("Numeričke kolone:", numericke)
print("Tekstualne kolone:", tekstualne)


# ---------- Zadatak 2: odabir kolona ----------
print("\n===== ZADATAK 2 =====")
print(df[["Age", "Sleep Duration"]])
print(df[["Stress Level", "Quality of Sleep"]])


# ---------- Zadatak 3: indeksiranje (filtriranje) ----------
print("\n===== ZADATAK 3 =====")
zene_starije_od_30 = df.loc[(df["Gender"] == "Female") & (df["Age"] > 30)]
print("Žene starije od 30:", len(zene_starije_od_30))
print(zene_starije_od_30)

visok_stres = df.loc[df["Stress Level"] > 7]
print("\nStress Level > 7:", len(visok_stres))
print(visok_stres)


# ---------- Zadatak 4: najmanje / najviše ----------
print("\n===== ZADATAK 4 =====")
print("Najmanje spava:")
print(df.loc[df["Sleep Duration"].idxmin()])

print("\nNajviše spava:")
print(df.loc[df["Sleep Duration"].idxmax()])

print("\nNajviši heart rate:")
print(df.loc[df["Heart Rate"].idxmax()])

print("\nNajmanje daily steps:")
print(df.loc[df["Daily Steps"].idxmin()])


# ---------- Zadatak 5: uzorci (stres i san) ----------
print("\n===== ZADATAK 5 =====")
high_stress = df[df["Stress Level"] > 7]
low_stress = df[df["Stress Level"] <= 3]

print("Prosječan san, visok stres (> 7):", round(high_stress["Sleep Duration"].mean(), 2), "h")
print("Prosječan san, nizak stres (<= 3):", round(low_stress["Sleep Duration"].mean(), 2), "h")
