sonlar=[1,2,3,4,5]
print(sonlar)
son=int(input("Son yoz"))
for i in sonlar:
    if i==son:
        sonlar.remove(i)
print(sonlar)