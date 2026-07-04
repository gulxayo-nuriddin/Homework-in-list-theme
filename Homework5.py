N=int(input())
sonlar=[]
for i in range (N):
    son=int(input(f"{i+1}-element"))
    sonlar.append(son)
count=0
for i in sonlar:
    if i%2==0:
        count+=1
print(count)




