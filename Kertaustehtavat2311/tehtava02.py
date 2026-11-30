# Kertaustehtävä 2: Voiton laskeminen

def laske_voitto(valmistuskustannus, myyntihinta, myyty_maara):
    kokonaiskustannus = valmistuskustannus * myyty_maara
    kokonais_tulo = myyntihinta * myyty_maara
    voitto = kokonais_tulo - kokonaiskustannus
    return voitto

valmistuskustannus = float(input("Anna tuotteen valmistuskustannus (€): "))
myyntihinta = float(input("Anna tuotteen myyntihinta (€): "))
myyty_maara = int(input("Kuinka monta tuotetta myytiin? : "))

voitto = laske_voitto(valmistuskustannus, myyntihinta, myyty_maara)

print(f"Kokonaisvoitto: {voitto} €")

if voitto < 0:
    print("tuotanto on tappiollista!")
else:
    print("tuotanto on kannattavaa!")