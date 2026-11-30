#Luo sanakirja oppilaista ja kursseista, joille he ovat ilmoittautuneet. 
oppilaat = {
    "Mimmi": ["Matematiikka", "Fysiikka"],
    "Elmeri": ["Kemia", "Biologia"],
    "Jaakko": ["Matematiikka", "Kemia"]
}

print("Oppilaat ja kurssit:")
for oppilas, kurssit in oppilaat.items():
    print(f"{oppilas}: {', '.join(kurssit)}")

# Kysy uusi oppilas ja kurssit
uusi_oppilas = input("Anna uuden oppilaan nimi: ")
uusi_kurssit = []

while True:
    kurssi = input("Anna kurssi (lopeta tyhjällä): ")
    if not kurssi:
        break
    uusi_kurssit.append(kurssi)

oppilaat[uusi_oppilas] = uusi_kurssit

print("\nPäivitetty sanakirja:")
for oppilas, kurssit in oppilaat.items():
    print(f"{oppilas}: {', '.join(kurssit)}")

# Funktio osallistujamäärän tarkistamiseen
def tarkista_osallistujat(kurssi):
    osallistujat = [oppilas for oppilas, kurssit in oppilaat.items() if kurssi in kurssit]
    print(f"Kurssilla '{kurssi}' on {len(osallistujat)} ilmoittautunutta.")
    for oppilas in osallistujat:
        print(f"  - {oppilas}")

# Kysy käyttäjältä tarkasteltava kurssi
tarkasteltava_kurssi = input("Anna tarkasteltava kurssi: ")
tarkista_osallistujat(tarkasteltava_kurssi)