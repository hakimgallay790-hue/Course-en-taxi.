nombre1 = float(input("Premier nombre : "))
nombre2 = float(input("Deuxième nombre : "))

if nombre1 == 0 or nombre2 == 0:
    print("Produit nul")

elif (nombre1 > 0 and nombre2 > 0) or (nombre1 < 0 and nombre2 < 0):
    print("Produit positif")

else:
    print("Produit négatif")