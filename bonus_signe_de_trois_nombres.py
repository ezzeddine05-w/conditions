volume =int(input("donner le volume en m³ :"))

if volume < 0 :
    print("Erreur : invalid volume ")
elif volume <= 6 :
    total = volume * 2
    print(f"A payer : {total:.2f}DH")
elif volume <= 14 :
    total = ((6*2) + (volume - 6)*5)
    print(f"A payer : {total:.2f}DH")
else :
    total = (6*2) + (14*5) +((volume - 20)*8)
    print(f"A payer :{total}DH")



