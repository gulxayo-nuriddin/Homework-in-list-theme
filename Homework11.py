N=int(input("Sonni kiriting:"))
sonlar=[]
for i in range(N):
    son=int (input(f"{i+1}-element"))#3-element
    sonlar.append(son)
sonlar_tuplesi=tuple(sonlar)
print(sonlar_tuplesi)