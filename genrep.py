#Author: Nima
#Date: 2025-10-07

print("Ei24 - genrep praktiskt prov ht25")

värden = input("Ange resistorer: ")

# Ta bort eventuella kommatecken
värden = värden.replace(",", " ").strip()

# Om användaren inte skrev något alls
if värden == "":
    print("Serieresistans:0")
    print("Parallellresistans:0")
else:
    lista = värden.split()
    resistorer = [float(x) for x in lista]
    
    seri = sum(resistorer)
    parallell = 1 / sum(1 / r for r in resistorer)
    
    print("Serieresistans:", seri)
    print("Parallellresistans:", parallell)

    