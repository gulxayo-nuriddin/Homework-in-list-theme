N=int(input())
sonlar=[]
for i in range(N):
    son=int( input(f"{i+1}-element: "))
    sonlar.append(son)
print(sonlar)
# print(sonlar[::-1])
for i in range(N//2):
    temp=sonlar[i]
    sonlar[i]=sonlar[N-i-1]
    sonlar[N-i-1]=temp
print(sonlar)