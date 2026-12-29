nombre1 = float(input("donner une nombre :"))
nombre2 = float(input("donner une nombre:"))

if nombre1 == 0 and nombre2 == 0 :
    print("produit nul")
elif (nombre1 < 0 and nombre2 > 0 ) or (nombre1 > 0 and nombre2 < 0):
    print("Produit négatif")
else:
    print("Produit positif")
    