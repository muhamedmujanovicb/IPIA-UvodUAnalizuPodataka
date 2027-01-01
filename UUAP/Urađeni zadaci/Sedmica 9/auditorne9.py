import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from pathlib import Path

folder = Path(__file__).parent
df = pd.read_csv(folder / "imdb_top_1000.csv")
img = np.asarray(Image.open(folder / "python.jpg"))

PRIKAZI_PRIMJERE = True


if PRIKAZI_PRIMJERE:
    # ================= DIO 1: OSNOVE MATPLOTLIBA =================

    # ---------- Primjer 1: prvi graf ----------
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 7, 11, 16]
    plt.plot(x, y)
    plt.title("Moj prvi graf")
    plt.xlabel("X osa")
    plt.ylabel("Y osa")
    plt.show()

    # ---------- Primjer 2: stilizacija ----------
    x = np.linspace(0, 10, 100)
    plt.plot(x, np.sin(x), label="sin(x)", color="blue", linewidth=2)
    plt.plot(x, np.cos(x), label="cos(x)", color="red", linestyle="--")
    plt.title("Trigonometrijske funkcije")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # ---------- Primjer 3: scatter plot ----------
    plt.figure(figsize=(10, 6))
    plt.scatter(df["IMDB_Rating"], df["Meta_score"], alpha=0.5, s=20, color="teal")
    plt.title("IMDB Rating vs Metascore")
    plt.xlabel("IMDB Rating")
    plt.ylabel("Metascore")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

    # ---------- Primjer 4: bar chart ----------
    top_reditelji = df["Director"].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    plt.barh(top_reditelji.index, top_reditelji.values, color="coral")
    plt.title("Top 10 reditelja u IMDB Top 1000")
    plt.xlabel("Broj filmova")
    plt.ylabel("Reditelj")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()

    # ---------- Primjer 5: histogram ----------
    prosjek_ocjena = df["IMDB_Rating"].mean()
    plt.figure(figsize=(10, 5))
    plt.hist(df["IMDB_Rating"], bins=20, color="steelblue", edgecolor="white", alpha=0.8)
    plt.axvline(prosjek_ocjena, color="red", linestyle="--", label=f"Prosjek: {prosjek_ocjena:.2f}")
    plt.title("Distribucija IMDB ocjena (Top 1000)")
    plt.xlabel("IMDB Rating")
    plt.ylabel("Broj filmova")
    plt.legend()
    plt.tight_layout()
    plt.show()

    # ---------- Primjer 6: subplots ----------
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    axes[0].hist(df["IMDB_Rating"], bins=20, color="steelblue")
    axes[0].set_title("Distribucija ocjena")
    axes[0].set_xlabel("IMDB Rating")
    axes[0].set_ylabel("Broj filmova")

    axes[1].scatter(df["IMDB_Rating"], df["No_of_Votes"], alpha=0.3, s=10, color="coral")
    axes[1].set_title("Rating vs Glasovi")
    axes[1].set_xlabel("IMDB Rating")
    axes[1].set_ylabel("Broj glasova")
    plt.tight_layout()
    plt.show()


    # ================= DIO 2: RAD SA SLIKAMA =================

    # ---------- Učitavanje i prikaz ----------
    print("===== SLIKA =====")
    print(type(img))
    plt.imshow(img)
    plt.title("Python — doslovno!")
    plt.axis("off")
    plt.show()

    # ---------- Kanali i colormaps ----------
    crveni_kanal = img[:, :, 0]
    print("Cijela slika:", img.shape)
    print("Jedan kanal:", crveni_kanal.shape)

    for mapa in ["viridis", "hot"]:
        plt.imshow(crveni_kanal, cmap=mapa)
        plt.colorbar()
        plt.title(f"Crveni kanal — {mapa} colormap")
        plt.show()

    # ---------- Histogram slike ----------
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    axes[0].imshow(img)
    axes[0].set_title("Originalna slika")
    axes[0].axis("off")

    axes[1].hist(crveni_kanal.ravel(), bins=range(257), color="red", alpha=0.7)
    axes[1].set_yscale("log")
    axes[1].set_title("Histogram crvenog kanala")
    axes[1].set_xlabel("Vrijednost piksela (0-255)")
    axes[1].set_ylabel("Broj piksela (log skala)")
    plt.tight_layout()
    plt.show()

    # ---------- Kontrast ----------
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    axes[0].imshow(crveni_kanal, cmap="gray")
    axes[0].set_title("Puni raspon (0-255)")
    axes[1].imshow(crveni_kanal, cmap="gray", clim=(50, 200))
    axes[1].set_title("clim=(50, 200)")
    axes[2].imshow(crveni_kanal, cmap="gray", clim=(100, 180))
    axes[2].set_title("clim=(100, 180)")
    for ax in axes:
        ax.axis("off")
    plt.tight_layout()
    plt.show()

    # ---------- Interpolacija ----------
    mala = Image.open(folder / "python.jpg")
    mala.thumbnail((64, 64))
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for ax, metoda in zip(axes, ["nearest", "bilinear", "bicubic"]):
        ax.imshow(mala, interpolation=metoda)
        ax.set_title(metoda)
        ax.axis("off")
    plt.tight_layout()
    plt.show()


# ================= DIO 3: ZADACI =================

# ---------- Zadatak 1: top žanrovi ----------
print("\n===== ZADATAK 1 =====")
df["PrviZanr"] = df["Genre"].str.split(",").str[0].str.strip()
top_zanrovi = df["PrviZanr"].value_counts().head(10)
print(top_zanrovi)

plt.figure(figsize=(10, 6))
plt.barh(top_zanrovi.index, top_zanrovi.values, color="teal")
for i, broj in enumerate(top_zanrovi.values):
    plt.text(broj + 2, i, str(broj), va="center")
plt.title("Top 10 žanrova u IMDB Top 1000")
plt.xlabel("Broj filmova")
plt.ylabel("Žanr")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()


# ---------- Zadatak 2: ocjene kroz decenije ----------
print("\n===== ZADATAK 2 =====")
df["Released_Year"] = pd.to_numeric(df["Released_Year"], errors="coerce")
df["Decenija"] = (df["Released_Year"] // 10) * 10
prosjek = df.groupby("Decenija")["IMDB_Rating"].mean()
print(prosjek.round(2))
print("\nBroj filmova po deceniji:")
print(df["Decenija"].value_counts().sort_index())

plt.figure(figsize=(10, 5))
plt.plot(prosjek.index, prosjek.values, "o-", color="navy",
         linewidth=2, markersize=8, label="Prosječna ocjena")
plt.title("Prosječna IMDB ocjena po deceniji")
plt.xlabel("Decenija")
plt.ylabel("Prosječna ocjena")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()


# ---------- Zadatak 3: 4 grafa u jednoj figuri ----------
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

axes[0, 0].hist(df["IMDB_Rating"], bins=20, color="steelblue")
axes[0, 0].set_title("Distribucija IMDB ocjena")
axes[0, 0].set_xlabel("IMDB Rating")
axes[0, 0].set_ylabel("Broj filmova")

axes[0, 1].hist(df["Meta_score"].dropna(), bins=20, color="coral")
axes[0, 1].set_title("Distribucija Metascore")
axes[0, 1].set_xlabel("Metascore")
axes[0, 1].set_ylabel("Broj filmova")

axes[1, 0].scatter(df["IMDB_Rating"], df["No_of_Votes"], alpha=0.3, s=10, color="purple")
axes[1, 0].set_title("Rating vs Glasovi")
axes[1, 0].set_xlabel("IMDB Rating")
axes[1, 0].set_ylabel("Broj glasova")

top5 = df["Director"].value_counts().head(5)
axes[1, 1].barh(top5.index, top5.values, color="green")
axes[1, 1].set_title("Top 5 reditelja")
axes[1, 1].set_xlabel("Broj filmova")
axes[1, 1].set_ylabel("Reditelj")
axes[1, 1].invert_yaxis()

plt.tight_layout()
plt.show()


# ---------- Zadatak 4: analiza slike ----------
print("\n===== ZADATAK 4 =====")
print(f"Shape: {img.shape}, dtype: {img.dtype}")

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

axes[0, 0].imshow(img)
axes[0, 0].set_title("Original")
axes[0, 0].axis("off")

axes[0, 1].imshow(img[:, :, 1], cmap="Greens")
axes[0, 1].set_title("Zeleni kanal")
axes[0, 1].axis("off")

siva = img.mean(axis=2)
axes[1, 0].imshow(siva, cmap="gray")
axes[1, 0].set_title("Grayscale")
axes[1, 0].axis("off")

for i, boja in enumerate(["red", "green", "blue"]):
    axes[1, 1].hist(img[:, :, i].ravel(), bins=range(257), color=boja, alpha=0.5, label=boja.upper())
axes[1, 1].set_yscale("log")
axes[1, 1].set_title("RGB histogram")
axes[1, 1].set_xlabel("Vrijednost piksela (0-255)")
axes[1, 1].set_ylabel("Broj piksela (log skala)")
axes[1, 1].legend()

plt.tight_layout()
plt.show()


# ---------- Zadatak 5: mini challenge ----------
print("\n===== ZADATAK 5 =====")
print("Pitanje: Koji žanrovi zarađuju najviše?")
df["Zarada_mil"] = df["Gross"].str.replace(",", "").astype(float) / 1_000_000
sa_zaradom = df.dropna(subset=["Zarada_mil"])

broj_filmova = sa_zaradom["PrviZanr"].value_counts()
dovoljno = broj_filmova[broj_filmova >= 10].index
odabrani = sa_zaradom[sa_zaradom["PrviZanr"].isin(dovoljno)]
zarada = odabrani.groupby("PrviZanr")["Zarada_mil"].mean().sort_values(ascending=False)
print(zarada.round(1))

plt.figure(figsize=(10, 6))
plt.barh(zarada.index, zarada.values, color="seagreen")
for i, iznos in enumerate(zarada.values):
    plt.text(iznos + 1, i, f"{iznos:.0f}", va="center")
plt.title("Prosječna zarada po žanru (najmanje 10 filmova s poznatom zaradom)")
plt.xlabel("Prosječna zarada (milioni $)")
plt.ylabel("Žanr")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
