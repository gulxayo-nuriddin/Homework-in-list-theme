N= int(input("N sonini kiriting: "))
sonlar=[]
for i in range(N):
    son=int(input(f"{i+1}-element"))
    sonlar.append(son)
manfiylar=[]
musbat_bormi=True
for i in sonlar:
    if i<0:
        manfiylar.append(i)
        musbat_bormi=False

if  musbat_bormi:
      print("Manfiy mavjud emas: ")
else:
     print(manfiylar)

