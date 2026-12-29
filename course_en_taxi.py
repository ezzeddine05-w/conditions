prix = float(input("donner le prix aux compteure:"))
heure = int(input("donner l'heure:"))

if prix < 0 or heure < 0 or heure > 23 :
    print("Erreur : prix ou heure invalid")

elif heure >= 20 or heure < 6 :
    total = prix * 1.5
    print (f"le prix a payer est : {total:.2f}DH")
else :
    print(f"le prix a payer est {prix:.2f}DH")



