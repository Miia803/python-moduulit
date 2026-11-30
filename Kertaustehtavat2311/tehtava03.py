#Tehtävä 3: Tuotannon analysointi
tuotanto = [120, 150, 90, 180, 160]

def analysoi_tuotanto(tuotantomäärät):
    kokonaismäärä = sum(tuotantomäärät)
    keskiarvo = kokonaismäärä / len(tuotantomäärät)
    return kokonaismäärä, keskiarvo

kokonaismäärä, keskiarvo = analysoi_tuotanto(tuotanto)

print("Tuotantomäärät:", tuotanto)
print(f"Tuotannon kokonaismäärä: {kokonaismäärä}")
print(f"Keskimäärin päivätuotanto: {keskiarvo}")
