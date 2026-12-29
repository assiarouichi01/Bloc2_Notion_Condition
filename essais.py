#x =float(input("donner un nm: "))
#if x % 2 == 0:
#   print("pair")

#else :
#    print("Impair")
note =float(input("donner votre note: "))
if note >= 0 and note <= 10:
    print("non admis")
elif note > 10 and note <= 14:
    print ("passable")
elif note > 14 and note <= 16:
    print ("bien")
elif note >16 and note >= 18:
    print("trés bien")
else :
    print("excellent")


 