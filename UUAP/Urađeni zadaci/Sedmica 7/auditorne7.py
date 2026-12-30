import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).parent
df = pd.read_csv(folder / "account_profiles.csv")
edges = pd.read_csv(folder / "network_edges.csv")
fp = pd.read_csv(folder / "fraud_patterns.csv")

PRIKAZI_GRAFOVE = True


# ================= DIO 1: UVODNI PRIMJERI =================

# ---------- Primjer 1: učitavanje i prvi pogled ----------
print("===== PRIMJER 1 =====")
print(df.shape)
print(df.columns)
print(df.head())
df.info()

print("\nMreža računa:", edges.shape)
print(edges.head())
print(edges.isnull().sum())

# ---------- Primjer 2: dropna() ----------
print("\n===== PRIMJER 2 =====")
edges_rings = edges.dropna(subset=["ring_id"])
print("Prije dropna():", edges.shape)
print("Poslije dropna():", edges_rings.shape)
print("Broj različitih prstena:", edges_rings["ring_id"].nunique())

# ---------- Primjer 3: fillna() ----------
print("\n===== PRIMJER 3 =====")
edges_filled = edges.fillna({"ring_id": "NEPOZNAT"})
print(edges_filled["ring_id"].value_counts().head(5))

# ---------- Primjer 4: map() ----------
print("\n===== PRIMJER 4 =====")
tip_prevod = {
    "personal": "Lični",
    "business": "Poslovni",
    "premium": "Premium"
}
df["tip_racuna"] = df["account_type"].map(tip_prevod)
print(df[["account_id", "account_type", "tip_racuna"]].head())


# ================= DIO 2: ZADACI =================

# ---------- Zadatak 1: profil prevaranta ----------
print("\n===== ZADATAK 1 =====")
sa_prevarama = df[df["fraud_count"] > 0]
print(f"Računa s prevarama: {len(sa_prevarama)} od {len(df)}")

prevaranti = df[df["is_fraudster"] == 1]
neprevaranti = df[df["is_fraudster"] == 0]
print(f"Risk score prevaranta:   {prevaranti['risk_score'].mean():.1f}")
print(f"Risk score neprevaranta: {neprevaranti['risk_score'].mean():.1f}")

prevaranti_bez_2fa = prevaranti[prevaranti["has_2fa"] == 0]
procenat = len(prevaranti_bez_2fa) / len(prevaranti) * 100
print(f"Prevaranti bez 2FA: {procenat:.1f}%")


# ---------- Zadatak 2: čišćenje mreže prevara ----------
print("\n===== ZADATAK 2 =====")
print("Veza bez ring_id:", edges["ring_id"].isnull().sum())

edges_clean = edges.dropna(subset=["ring_id"])
print("Nakon čišćenja:", edges_clean.shape)

print("\nBroj veza po tipu dijeljenja:")
print(edges_clean["shared_type"].value_counts())

veze_po_prstenu = edges_clean["ring_id"].value_counts()
najveci_prsteni = veze_po_prstenu[veze_po_prstenu == veze_po_prstenu.max()]
print("\nNajviše veza u jednom prstenu:", veze_po_prstenu.max())
print("Broj prstena s toliko veza:", len(najveci_prsteni))


# ---------- Zadatak 3: prevođenje i transformacija ----------
print("\n===== ZADATAK 3 =====")
fp["fraud_pattern"] = fp["fraud_pattern"].replace({
    "card_not_present": "CNP prevara",
    "account_takeover": "Preuzimanje računa",
    "card_present_stolen": "Ukradena kartica",
    "friendly_fraud": "Lažna reklamacija",
    "atm_fraud": "ATM prevara",
    "money_laundering": "Pranje novca",
    "identity_theft": "Krađa identiteta"
})
print(fp[["fraud_pattern", "transaction_count", "fraud_share_pct"]])

df.loc[df["risk_score"] > 50, "rizik_kategorija"] = "Visok"
df.loc[(df["risk_score"] > 25) & (df["risk_score"] <= 50), "rizik_kategorija"] = "Srednji"
df.loc[df["risk_score"] <= 25, "rizik_kategorija"] = "Nizak"
print("\nBroj računa po kategoriji rizika:")
print(df["rizik_kategorija"].value_counts())


# ---------- Zadatak 4: duplikati ----------
print("\n===== ZADATAK 4 =====")
print("Potpuno identičnih redova:", edges.duplicated().sum())
print("Duplikata po koloni shared_type:", edges.duplicated(subset=["shared_type"]).sum())

jedinstveni = edges.drop_duplicates(subset=["account_a"])
print(f"Svi redovi: {len(edges)}, jedinstveni account_a: {len(jedinstveni)}")


# ---------- Zadatak 5: mini challenge ----------
print("\n===== ZADATAK 5 =====")
print("Pitanje: Da li računi bez 2FA imaju veći fraud_rate?")
bez_2fa = df[df["has_2fa"] == 0]
sa_2fa = df[df["has_2fa"] == 1]
stopa_bez = bez_2fa["fraud_rate"].mean() * 100
stopa_sa = sa_2fa["fraud_rate"].mean() * 100

print(f"Računi bez 2FA imaju prosječnu stopu prevare {stopa_bez:.2f}%, a računi s 2FA {stopa_sa:.2f}%.")
print("To je povezanost, a ne dokaz da nedostatak 2FA uzrokuje prevare.")


# ================= BONUS =================
df_bs = df.rename(columns={
    "risk_score": "ocjena_rizika",
    "fraud_count": "broj_prevara",
    "is_fraudster": "je_prevarant"
})
print("\n===== BONUS =====")
print(df_bs[["account_id", "ocjena_rizika", "broj_prevara", "je_prevarant"]].head())

if PRIKAZI_GRAFOVE:
    fp_sorted = fp.sort_values("fraud_share_pct", ascending=True)
    plt.barh(fp_sorted["fraud_pattern"], fp_sorted["fraud_share_pct"], color="crimson")
    plt.title("Udio svake vrste prevare (%)")
    plt.xlabel("Procenat (%)")
    plt.tight_layout()
    plt.show()

    uzorak = df.sample(5000, random_state=42)
    plt.scatter(uzorak["risk_score"], uzorak["fraud_rate"], alpha=0.3, s=10, color="steelblue")
    plt.title("Risk score i stopa prevare (uzorak od 5000 računa)")
    plt.xlabel("Risk score")
    plt.ylabel("Stopa prevare")
    plt.tight_layout()
    plt.show()
