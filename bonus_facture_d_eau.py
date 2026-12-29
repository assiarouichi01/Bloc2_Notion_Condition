volume=int(input("Donner le volume en mètre cube: "))
a = volume  - 6
b = a - 14
payer = 6 * 2 + 14 * 5 + b * 8
if volume > 0 :
    print(f"Volume en m³ : {volume}")
    print(f"À payer : {payer} DH")
else :
    print("Erreur.")