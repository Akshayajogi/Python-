n = int(input("Enter N: "))

if n < 0:
    print("Enter a non-negative number")
else:
    total = 0

    for i in range(1, n + 1):
        total += i

    print("Sum:", total)
