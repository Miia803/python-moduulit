import random 

def noppa(tahkot):
    return random.randint(1,tahkot)

#pääohjelma
tahkot = int(input("Mikä on maksimiluku? "))

silmaluku = 0

while silmaluku !=6:
    silmaluku = noppa(tahkot)
    print (silmaluku)