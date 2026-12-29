prix=int(input("Prix au compteur: "))
heure=int(input("L'heure: "))

if heure > 0 and heure <= 5:
    payer= prix *1.5
    print(f"Prix au compteur : {prix}dh")
    print(f"Heure (0 à 23) : {heure}")
    print(f"À payer : {payer}dh")
elif heure >= 6 and heure <= 19:
    print(f"Prix au compteur : {prix}dh")

else:
    payer= prix *1.5
    print(f"Prix au compteur : {prix}dh")
    print(f"Heure (0 à 23) : {heure}")
    print(f"À payer : {payer}dh")
