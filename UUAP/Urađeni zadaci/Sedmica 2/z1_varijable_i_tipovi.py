# =============================================================
# ZADATAK 1: Varijable, unos i aritmetika   (~7 minuta)
# =============================================================

# a) Napiši program koji pita korisnika za ime i godinu rođenja,
#    a zatim ispiše poruku oblika:
#       "Zdravo Amra, ove godine puniš 21, a 2030. ćeš imati 25 godina."
#    Savjet: input() vraća tekst -> koristi int()

TRENUTNA_GODINA = 2026

# TODO: tvoj kod ovdje
print("Unesite vaše ime i godinu rođenja:")
print("Ime:")
ime = input()
print("Godina rodjenja:")
godina_rodjenja = input()

print(f"Zdravo {ime}, ove godine puniš {TRENUTNA_GODINA-int(godina_rodjenja)}, a 2030. ćeš imati {2030-int(godina_rodjenja)} godina.")

# b) Korisnik unese broj sekundi (npr. 3725).
#    Ispiši koliko je to sati, minuta i sekundi:
#       "3725 s = 1 h 2 min 5 s"
#    Savjet: koristi // (cjelobrojno dijeljenje) i % (ostatak)

# TODO: tvoj kod ovdje

print("Unesite broj sekundi:")
broj_sekundi = input()
print("Pretvorene vrijednosti:")
print(f"{broj_sekundi} s = {int(broj_sekundi)//3600} h {int(broj_sekundi)%3600//60} min {int(broj_sekundi)%60} s")
