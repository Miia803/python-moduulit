def neliosumma (eka, toka):
    ns = eka**2 + toka**2
    return ns

#pääohjelma

luku1 = float(input("Anna ensimmäinen luku: "))
luku2 = float(input("Anna toinen luku: "))

tulos = neliosumma(luku1, luku2)

print(f"Neliosumma on: {tulos}")
