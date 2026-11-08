import math

def yksikkohinta(halkaisija, hinta):
    """Laskee yksikköhinnan neliömetreissä"""
    sade = halkaisija / 2 /100
    pinta_ala = math.pi * sade ** 2
    return hinta / pinta_ala

#pääohjelma
halkaisija1 = float(input("Anna halkaisija (cm): "))
hinta1 = float(input("Anna hinta (€): "))

halkaisija2 = float(input("Anna halkaisija (cm): "))
hinta2 = float(input("Anna hinta (€): "))

yksikkohinta1 = yksikkohinta(halkaisija1, hinta1)
yksikkohinta2 = yksikkohinta(halkaisija2, hinta2)

print(f"Pizza 1: {yksikkohinta1:.2f} €/m²")
print(f"Pizza 2: {yksikkohinta2:.2f} €/m²")

if yksikkohinta1 < yksikkohinta2:
    print("Pizza 1 on edullisempi.")
elif yksikkohinta2 < yksikkohinta1:
    print("Pizza 2 on edullisempi.")
else:
    print("Pizzat ovat samanarvoisia.")

    