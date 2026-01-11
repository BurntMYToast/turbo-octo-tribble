n = int(input("Enter the value of n: "))

print ("number from {0} to {1} are:".format(n, 1))

for i in range(n, 0, -1):
    print(i)
    n = int(input("Enter the base: "))
    p = int(input("Enter the power: "))

    result = n ** p
    print(f"The result of {n} raised to the power {p} is: {result}")