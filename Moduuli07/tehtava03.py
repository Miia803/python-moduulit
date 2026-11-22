lentoasemat = {}

while True:
    valinta = input("uusi, hae, lopeta): ")

    if valinta == "lopeta":
        break
        

    elif valinta == "uusi":
        koodi = input("Anna ICAO-koodi: ") 
        nimi = input("Anna lentoaseman nimi: ") 
        lentoasemat[koodi] = nimi

    elif valinta == "hae":
        koodi = input("Anna haettavan lentoaseman ICAO-koodi: ")
        if koodi in lentoasemat:
            print(lentoasemat[koodi])
        else:
            print("Lentoasemaa ei löydy.")

    