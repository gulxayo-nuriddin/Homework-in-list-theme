N=int (input("N sonini kiriting: "))
sonlar=[]
for i in range(N):
    son=int (input(f"{i+1}-element"))
    sonlar.append(son)
max=sonlar[0]
for i in sonlar:
    if max < i:
        max=i
print(max)