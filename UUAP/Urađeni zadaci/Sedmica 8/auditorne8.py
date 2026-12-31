import pandas as pd
from pathlib import Path

folder = Path(__file__).parent
izvjestaj = pd.read_csv(folder / "policijski_izvjestaj.csv")
osumnjiceni = pd.read_csv(folder / "osumnjiceni.csv", dtype={"telefon": str})
kartice = pd.read_csv(folder / "pristupne_kartice.csv")
svjedoci = pd.read_csv(folder / "izjave_svjedoka.csv")
telefoni = pd.read_csv(folder / "telefonski_zapisi.csv",
                       dtype={"telefon_pozivatelja": str, "telefon_primaoca": str})
finansije = pd.read_csv(folder / "finansijski_zapisi.csv")


# ================= DIO 1: DEMONSTRACIJA =================

# ---------- Primjer: merge() ----------
print("===== PRIMJER: merge() =====")
studenti = pd.DataFrame({
    "ime": ["Ana", "Emir", "Maja"],
    "ocjena": [9, 7, 10]
})
gradovi = pd.DataFrame({
    "ime": ["Ana", "Emir", "Maja"],
    "grad": ["Tuzla", "Sarajevo", "Mostar"]
})
print(studenti.merge(gradovi, on="ime"))

# ---------- Korak 0: dokazi ----------
print("\n===== KORAK 0 =====")
print("Osumnjičenih:", len(osumnjiceni))
print("Pristupnih zapisa:", len(kartice))
print("Izjava svjedoka:", len(svjedoci))
print("Telefonskih zapisa:", len(telefoni))
print("Finansijskih zapisa:", len(finansije))

# ---------- Korak 1: šta se desilo ----------
print("\n===== KORAK 1 =====")
ubistvo = izvjestaj[izvjestaj["tip"] == "ubistvo"]
print(ubistvo[["datum", "vrijeme", "lokacija", "opis"]].to_string(index=False))

# ---------- Korak 2: ko je najčešće dolazio u Tech Hub ----------
print("\n===== KORAK 2 =====")
tech_hub_sve = kartice[kartice["zgrada"] == "Tech Hub"]
sve = tech_hub_sve.merge(osumnjiceni, on="ime_prezime")
print("Broj različitih dana u Tech Hubu:")
print(sve.groupby("ime_prezime")["datum"].nunique().sort_values(ascending=False).to_string())


# ================= DIO 2: ISTRAGA =================

# ---------- Zadatak 1: ko je bio u Tech Hubu ----------
print("\n===== ZADATAK 1 =====")
tech_hub = kartice[(kartice["zgrada"] == "Tech Hub") & (kartice["datum"] == "2026-03-15")]
u_zgradi = tech_hub.merge(osumnjiceni, on="ime_prezime")
print("Ulazaka osumnjičenih:", len(u_zgradi))
print("Različitih osumnjičenih:", u_zgradi["ime_prezime"].nunique())
print(u_zgradi[["ime_prezime", "vrijeme_ulaza", "vrijeme_izlaza", "veza_sa_zrtvom"]]
      .sort_values("vrijeme_izlaza").to_string(index=False))

tokom = u_zgradi[(u_zgradi["vrijeme_izlaza"] > "19:30") | (u_zgradi["vrijeme_izlaza"].isna())]
print("\nU zgradi tokom ubistva (19:30-20:30):")
print(tokom[["ime_prezime", "vrijeme_ulaza", "vrijeme_izlaza"]].to_string(index=False))

ulasci = tech_hub[["ime_prezime", "zgrada"]].drop_duplicates()
svi = osumnjiceni.merge(ulasci, on="ime_prezime", how="left")
nisu_bili = svi[svi["zgrada"].isna()]
print("\nBez ulaska karticom u Tech Hub 15. marta:", len(nisu_bili))
print(nisu_bili[["ime_prezime", "veza_sa_zrtvom"]].to_string(index=False))


# ---------- Zadatak 2: alibiji ----------
print("\n===== ZADATAK 2 =====")
print("Ukupno izjava:", len(svjedoci))

emir_izjave = svjedoci[svjedoci["spominje_osumnjicenog"] == "Emir Begović"]
print("\nIzjave o Emiru Begoviću:", len(emir_izjave))
print(emir_izjave[["izjava_id", "datum", "vrijeme", "svjedok", "opis"]].to_string(index=False))

dino_izjave = svjedoci[svjedoci["svjedok"] == "Dino Delić"]
print("\nIzjave koje je dao Dino Delić:", len(dino_izjave))
print(dino_izjave[["izjava_id", "vrijeme", "lokacija", "opis"]].to_string(index=False))

bez_imena = svjedoci[svjedoci["spominje_osumnjicenog"].isna()]
print("\nIzjave bez imena osumnjičenog:", len(bez_imena))
print(bez_imena[["izjava_id", "vrijeme", "lokacija", "opis"]].to_string(index=False))

odgovara_opisu = osumnjiceni[(osumnjiceni["visina_cm"] > 180) & (osumnjiceni["boja_kose"] == "crna")]
print("\nOdgovaraju opisu (viši od 180 cm, crna kosa):")
print(odgovara_opisu[["ime_prezime", "visina_cm", "boja_kose"]].to_string(index=False))

opis_i_zgrada = odgovara_opisu.merge(tokom[["ime_prezime", "vrijeme_ulaza", "vrijeme_izlaza"]], on="ime_prezime")
print("\nOdgovaraju opisu i bili su u zgradi tokom ubistva:")
print(opis_i_zgrada[["ime_prezime", "vrijeme_ulaza", "vrijeme_izlaza"]].to_string(index=False))


# ---------- Zadatak 3: telefonski zapisi ----------
print("\n===== ZADATAK 3 =====")
imenik = osumnjiceni[["ime_prezime", "telefon"]]

pozivi = telefoni.merge(imenik, left_on="telefon_pozivatelja", right_on="telefon", how="left")
pozivi = pozivi.rename(columns={"ime_prezime": "pozivatelj"}).drop(columns="telefon")

pozivi = pozivi.merge(imenik, left_on="telefon_primaoca", right_on="telefon", how="left")
pozivi = pozivi.rename(columns={"ime_prezime": "primalac"}).drop(columns="telefon")

kasno = pozivi[(pozivi["datum"] == "2026-03-15") & (pozivi["vrijeme"] > "20:00")]
print("Zapisi 15. marta nakon 20:00:")
print(kasno[["vrijeme", "pozivatelj", "telefon_primaoca", "primalac", "trajanje_sekundi", "tip"]]
      .sort_values("vrijeme").to_string(index=False))

nepoznati = pozivi[pozivi["primalac"].isna()]
print("\nBrojevi koji ne pripadaju nijednom osumnjičenom:")
print(nepoznati["telefon_primaoca"].value_counts().to_string())

emir_nepoznati = kasno[(kasno["pozivatelj"] == "Emir Begović") & (kasno["primalac"].isna())]
emir_nepoznati = emir_nepoznati.sort_values("vrijeme")
print("\nEmirovi pozivi na nepoznat broj nakon 20:00:")
print(emir_nepoznati[["vrijeme", "telefon_primaoca", "trajanje_sekundi"]].to_string(index=False))


# ---------- Zadatak 4: finansije ----------
print("\n===== ZADATAK 4 =====")
print("Broj zapisa po osobi:")
print(finansije["ime_prezime"].value_counts().to_string())

bilans = finansije.groupby("ime_prezime")["iznos_KM"].sum().sort_values()
print("\nOsobe s negativnim bilansom (KM):")
print(bilans[bilans < 0].to_string())

osiguranje = finansije[finansije["kategorija"] == "osiguranje"]
print("\nZapisi o osiguranju:")
print(osiguranje[["ime_prezime", "datum", "iznos_KM", "opis"]].sort_values("datum").to_string(index=False))

neuspjele = finansije[finansije["iznos_KM"] == 0]
print("\nZapisi s iznosom 0 KM:")
print(neuspjele[["ime_prezime", "datum", "opis"]].to_string(index=False))


# ---------- Zadatak 5: izvještaj ----------
print("\n===== ZADATAK 5 =====")
pocinilac = opis_i_zgrada.iloc[0]
ime = pocinilac["ime_prezime"]
prvi_poziv = emir_nepoznati.iloc[0]
drugi_poziv = emir_nepoznati.iloc[1]

print("=" * 55)
print("IZVJEŠTAJ O ISTRAZI — Slučaj Dr. Emina Softić")
print("=" * 55)
print(f"Počinilac: {ime} ({pocinilac['godine']}), {pocinilac['veza_sa_zrtvom']}")
print(f"Motiv: bilans od {bilans[ime]:.0f} KM i životno osiguranje žrtve, čiji je on korisnik.")
print(f"Dokaz 1 (prisustvo): ušao je u {pocinilac['vrijeme_ulaza']}, a izašao u {pocinilac['vrijeme_izlaza']}. "
      "Jedini drugi osumnjičeni u zgradi, Dino Delić, bio je na recepciji.")
print("Dokaz 2 (svjedoci): u 20:15 je visok muškarac tamne kose izašao iz pravca kancelarije 301, "
      f"a {ime} je visok {pocinilac['visina_cm']} cm i ima crnu kosu.")
print(f"Dokaz 3 (telefon): zvao je nepoznat broj {prvi_poziv['telefon_primaoca']} u {prvi_poziv['vrijeme']} "
      f"({prvi_poziv['trajanje_sekundi']} s) i ponovo u {drugi_poziv['vrijeme']} ({drugi_poziv['trajanje_sekundi']} s).")
print("Dokaz 4 (finansije): na dan ubistva mu je propala transakcija zbog nedovoljno sredstava.")
print(f"Zaključak: svi dokazi zajedno ukazuju na osobu {ime}.")
print("=" * 55)
