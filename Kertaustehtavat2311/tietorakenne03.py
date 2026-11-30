#sanakirja, joka ylläpitää tehtaan varastotietoja.


varasto = {
    "Pöytä": (20, "kpl"),
    "Tuoli": (50, "kpl"),
    "Hylly": (15, "kpl")
}

print("Varastossa olevat tuotteet:")
for tuote, (maara, yksikko) in varasto.items():
    print(f"{tuote}: {maara} {yksikko} kpl")

tuote = input("Mitä tuotetta lisätään varastoon?: ")
lisattava_maara = int(input("Kuinka monta lisätään? : kpl"))

if tuote in varasto:
    varasto[tuote] = (varasto[tuote][0] + lisattava_maara, varasto[tuote][1])
else:
    varasto[tuote] = (lisattava_maara, "kpl")

print("Päivitetty varastotilanne:")
for tuote, (maara, yksikko) in varasto.items():
    print(f"{tuote}: {maara} {yksikko} kpl")
