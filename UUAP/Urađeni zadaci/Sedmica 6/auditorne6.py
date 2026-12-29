import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# CSV se učitava iz istog foldera u kojem je ovaj fajl.
folder = Path(__file__).parent
df = pd.read_csv(folder / "imdb_top_1000.csv")

# Bonus grafovi otvaraju prozore. Stavite False ako ih ne želite.
PRIKAZI_GRAFOVE = True


# ================= DIO 1: UVODNI PRIMJERI =================

# ---------- Primjer 1: učitavanje i prvi pogled ----------
print("===== PRIMJER 1 =====")
print(df.shape)
print(df.columns)
print(df.head())
df.info()
print(df.describe())

# ---------- Primjer 2: čišćenje Runtime kolone ----------
print("\n===== PRIMJER 2 =====")
df["Runtime_min"] = df["Runtime"].str.replace(" min", "").astype(int)
print(f"Prosječno trajanje: {df['Runtime_min'].mean():.1f} minuta")
print(f"Najkraći film:      {df['Runtime_min'].min()} minuta")
print(f"Najduži film:       {df['Runtime_min'].max()} minuta")

# ---------- Primjer 3: filtriranje po žanru ----------
print("\n===== PRIMJER 3 =====")
drame = df[df["Genre"].str.contains("Drama")]
komedije = df[df["Genre"].str.contains("Comedy")]

print(f"Broj drama: {len(drame)} od {len(df)}")
top_drame = drame.sort_values("IMDB_Rating", ascending=False).head(10)
print(top_drame[["Series_Title", "Released_Year", "IMDB_Rating"]])

print(f"\nBroj komedija: {len(komedije)}")
print(f"Prosjek ocjena drama:    {drame['IMDB_Rating'].mean():.2f}")
print(f"Prosjek ocjena komedija: {komedije['IMDB_Rating'].mean():.2f}")


# ================= DIO 2: ZADACI =================

# ---------- Zadatak 1: najproduktivniji redatelji ----------
print("\n===== ZADATAK 1 =====")
top_redatelji = df["Director"].value_counts().head(10)
print(top_redatelji)

print("\nProsječan IMDB rating za 3 redatelja s najviše filmova:")
for redatelj in top_redatelji.index[:3]:
    filmovi = df[df["Director"] == redatelj]
    print(f"{redatelj}: {filmovi['IMDB_Rating'].mean():.2f} ({len(filmovi)} filmova)")


# ---------- Zadatak 2: filmovi po decenijama ----------
print("\n===== ZADATAK 2 =====")
# errors="coerce": jedan film (Apollo 13) ima "PG" umjesto godine, pa postaje NaN
df["Released_Year"] = pd.to_numeric(df["Released_Year"], errors="coerce")
df["Decade"] = (df["Released_Year"] // 10) * 10

po_decenijama = df["Decade"].value_counts().sort_index()
print("Broj filmova po decenijama:")
print(po_decenijama)
print("Najviše filmova ima decenija:", int(po_decenijama.idxmax()))

prosjek_decenija = df.groupby("Decade")["IMDB_Rating"].mean()
print("\nProsječan rating po deceniji:")
print(prosjek_decenija.round(2))
print("Najveći prosjek ima decenija:", int(prosjek_decenija.idxmax()))


# ---------- Zadatak 3: čišćenje Gross kolone ----------
print("\n===== ZADATAK 3 =====")
print("Filmova bez podatka o zaradi:", df["Gross"].isnull().sum())

# float, ne int, jer kolona ima NaN vrijednosti
df["Gross_clean"] = df["Gross"].str.replace(",", "").astype(float)

idx = df["Gross_clean"].idxmax()
print("Najviše je zaradio:")
print(df.loc[idx, ["Series_Title", "Gross_clean"]])


# ---------- Zadatak 4: najpopularniji glumci ----------
print("\n===== ZADATAK 4 =====")
all_stars = pd.concat([df["Star1"], df["Star2"], df["Star3"], df["Star4"]])
print(all_stars.value_counts().head(10))


# ---------- Zadatak 5: mini challenge ----------
print("\n===== ZADATAK 5 =====")
# Pitanje: zarađuju li bolje ocijenjeni filmovi više?
sa_zaradom = df.dropna(subset=["Gross_clean"])
najbolji = sa_zaradom[sa_zaradom["IMDB_Rating"] >= 8.5]
ostali = sa_zaradom[sa_zaradom["IMDB_Rating"] < 8.5]

# median() umjesto mean(): par ogromnih blockbustera bi previše povukao prosjek
zarada_najbolji = najbolji["Gross_clean"].median() / 1_000_000
zarada_ostali = ostali["Gross_clean"].median() / 1_000_000
korelacija = sa_zaradom["IMDB_Rating"].corr(sa_zaradom["Gross_clean"])

print(f"Medijan zarade, rating >= 8.5: {zarada_najbolji:.1f} miliona $ ({len(najbolji)} filmova)")
print(f"Medijan zarade, rating <  8.5: {zarada_ostali:.1f} miliona $ ({len(ostali)} filmova)")
print(f"Korelacija ratinga i zarade:   {korelacija:.2f}")


# ================= BONUS: VIZUALIZACIJA =================
if PRIKAZI_GRAFOVE:
    # Bar chart redatelja
    top_redatelji.plot(kind="barh", color="steelblue")
    plt.title("Top 10 redatelja u IMDB Top 1000")
    plt.xlabel("Broj filmova")
    plt.ylabel("Redatelj")
    plt.tight_layout()
    plt.show()

    # Scatter plot: rating vs zarada
    plt.scatter(sa_zaradom["IMDB_Rating"], sa_zaradom["Gross_clean"],
                alpha=0.4, s=15, color="steelblue")
    plt.title("IMDB Rating vs Zarada")
    plt.xlabel("IMDB Rating")
    plt.ylabel("Gross ($)")
    plt.tight_layout()
    plt.show()
