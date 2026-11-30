#Tietorakenne. Luo sanakirja. 

hedelmat = {"omena": 2.5, "banaani": 1.8, "sitruuna": 3.0}
input_hedelma = input("Anna hedelmän nimi (lopeta tyhjällä syötteellä): ")
yhteishinta = 0.0
print("Hinnasto:", hedelmat)
while input_hedelma != "":
    if input_hedelma in hedelmat:
        hinta = hedelmat[input_hedelma]
        print(f"{input_hedelma} hinta on {hinta} €")
        yhteishinta += hinta
    else:
        print(f"{input_hedelma} ei löydy hinnastosta.")
        lisaa = input("Haluatko lisätä sen hinnastoon? (kyllä/ei): ")
        if lisaa.lower() == "kyllä":
            uusi_hinta = float(input(f"Anna {input_hedelma} hinta (€): "))
            hedelmat[input_hedelma] = uusi_hinta
            print(f"{input_hedelma} on lisätty hinnastoon hinnalla {uusi_hinta} €")
    input_hedelma = input("Anna hedelmän nimi (lopeta tyhjällä syötteellä): ")
print(f"Yhteensä: {yhteishinta} €")
print("Päivitetty hinnasto:", hedelmat)