#määritellään funktio ennen kuin sitä voi kutsua

def tervehdi(kerrat):
    for i in range(kerrat):
        print("hyvää päivää " + str(i+1) + " .kerran.")
    print(f"hyvää päivää {kerrat} kertaa.")
    return

#pääohjelma

print("Testataan tehrvehdys-funktiota:")


tervehdi("Moi", 2)
print("testataan vielä varmistukseksi..")
tervehdi("Hello!", 5)


#huom. kaksi print vaihtoehtoa str ja f 

