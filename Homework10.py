sonlar=[1,2,3,4,5]
print(sonlar)
son=int(input("Son yoz"))
topdim=True
for i in sonlar:
    if i==son:
        topdim=False
if topdim:
    print("Yoq")
else:
    print("mavjud")
