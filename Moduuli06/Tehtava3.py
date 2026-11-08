def gallonat_litroiksi(gallonat):
    return gallonat * 3.785 

#pääohjelma
gallonat = float(input("anna gallonamäärä: "))

while gallonat >= 0:
    litrat = gallonat_litroiksi(gallonat)
    print ("litroina: ", litrat)
    gallonat = float(input("anna gallonamäärä: "))

print ("ohjelma päättyy.")


