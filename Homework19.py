son_tup=(1,3,3,7,5)
son=int(input("Sonni kiriting:"))
tap=True
for i in son_tup:
    if son==i:
        tap=False
if tap:
    print("yoq")
else:
    print("bor")
