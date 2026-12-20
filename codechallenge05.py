x = int(input("input size of a"))
for a in range(x):
    for b in range (x):
        if a + b == x-1 or b==a:
            print("*", end="")
        else:
            print(" ", end="")
    print()
