#määritellään funktio ennen kuin sitä voi kutsua

def tervehdi(tervehdys, kerrat):
    for i in range(kerrat):
        print("tervehdys " + str(i+1) + " .kerran.")
    
    return

#pääohjelma

print("Testataan tehrvehdys-funktiota:")
tervehdi("Moi", 3)
print("testataan vielä varmistukseksi..")
tervehdi("Hei", 5)

#kannattaa osata kokeessa 
