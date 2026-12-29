
prix=int(input("Prix au compteur: "))
heure=int(input("L'heure: "))
for prix > 0:
        
        print(f"Prix au compteur : {prix}dh")
        
elif heure > 0 and heure <= 5:
        payer= prix *1.5
        print(f"Heure (0 à 23) : {heure}")
        print(f"À payer : {payer}dh")
elif heure >= 6 and heure <= 19:
        print(f"Prix au compteur : {prix}dh")

elif heure > 19 and heure <= 23:
        payer= prix *1.5
        print(f"Prix au compteur : {prix}dh")
        print(f"Heure (0 à 23) : {heure}")
        print(f"À payer : {payer}dh")
else :
        print("Erreur.")

