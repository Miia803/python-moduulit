#Kirjoita ohjelma, joka kysyy käyttäjältä kuukauden numeron ja tulostaa siitä vastaavan vuodenajan (kesä, kevät, syksy, talvi). Tallenna ohjelmassa kuukausia vastaavat vuoden ajat merkkijonona. 

kuukaudet = ["Tammikuu", "Helmikuu", "Maaliskuu", "Huhtikuu", "Toukokuu", "Kesäkuu", "Heinäkuu", "Elokuu", "Syyskuu", "Lokakuu", "Marraskuu", "Joulukuu"]

vuodenajat = ["Talvi", "Kevät", "Kesä", "Syksy"]

kuukausi = int(input("Anna kuukauden numero (1-12): "))

if 1 <= kuukausi <= 12:
    print(f"Kuukausi {kuukausi} on {kuukaudet[kuukausi - 1]}")
    print(f"Vuodenajo: {vuodenajat[(kuukausi % 12) // 3]}")
else:
    print("Virheellinen kuukauden numero. Anna luku väliltä 1-12.")
