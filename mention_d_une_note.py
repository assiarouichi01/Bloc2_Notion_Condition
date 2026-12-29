note =float(input("donner votre note: "))
if note < 0 and note < 20:
    print("Note invalide")
elif  note >= 0 and note < 10:
    print("Non admis")
elif note > 10 and note < 12:
    print ("Passable")
elif note >= 12 and note < 14:
    print ("Assez bien")
elif note >= 14 and note > 16:
    print("Bien")
else :
    print("Très bien")

