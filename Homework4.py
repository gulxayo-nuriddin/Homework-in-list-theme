N=int(input("N ni kirito'ring:"))
sonlar=[]
for i in range(N):
    son=int (input(f"{i+1}-element"))
    sonlar.append(son)
minimum=sonlar[0]
for i in range(N):
    if minimum > sonlar[i]:
        minimum=sonlar[i]
print(minimum)


