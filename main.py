a = set()
b = set()
while True:
    x = input("Please input set A (type end to end):")
    if x == "end" or x == "End" or x == "END":
        break
    else:
        a.add(x)
while True:
    y = input("Please input set B (type end to end):")
    if y == "end" or y == "End" or y == "END":
        break
    else:
        b.add(y)
intersection = a.intersection(b)
print(f"Intersection of A and B is : {intersection}")
