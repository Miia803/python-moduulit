import random 

def noppa():
    return random.randint(1,6)

#pääohjelma
silmaluku = 0

while silmaluku !=6:
    silmaluku = noppa()
    print(silmaluku)
