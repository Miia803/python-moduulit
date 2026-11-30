# Kertaustehtävä 1
def laske_kustannus(kappalehinta, maara):
    kokonaiskustannus = kappalehinta * maara
    return kokonaiskustannus

kappalehinta = float(input("Anna tuotteen valmistuskustannus (€):  "))

maara = int(input("Kuinka monta tuotetta valmistetaan? : "))

kokonaiskustannus = laske_kustannus(kappalehinta, maara)
print(f"Valmistuksen kokonaiskustannus: {kokonaiskustannus} €")

