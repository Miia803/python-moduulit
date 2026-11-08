def tervehdi(nimi): 
    print("moi" + nimi)
    return

def tervehdi_monesti(_nimi, kerrat):
    while kerrat >0:
        tervehdi(_nimi)
        kerrat -=1
    return

#pääohjelma
tervehdi_monesti("heidi", 3)

