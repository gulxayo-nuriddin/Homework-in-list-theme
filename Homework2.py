N= int (input("N ni kiriting"))
sonlar=[]
sum=0
for i in range(N):
    son=int (input(f"{i+1}-element"))
    sonlar.append(son)
print(sonlar)
for i in sonlar:
    sum+=i
print(sum)