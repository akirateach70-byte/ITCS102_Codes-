x = int(input("number of x: "))
y = 0

for a in range(999999):
    for b in range(x + 1):
        if b != x:
            b += 1
            print(b, end="\t")
        elif b == x:
            print("", end="\t")
    print("\n")
    