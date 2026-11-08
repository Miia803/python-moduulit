def karsi_parittomat(lista):
    uusi_lista = [] 
    for luku in lista:
        if luku %2 ==0:
            uusi_lista.append(luku)
    return uusi_lista

#pääohjelma
luvut = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

karsittu_lista = karsi_parittomat(luvut)

print("alkuperäinen lista:", luvut)
print("karsittu lista:", karsittu_lista)
