number = int(input("Enter a number: "))

if number < 0:
    print("Factorial not defined for negative numbers.")
else:
    result = 1
    for i in range(1, number + 1):
        result *= i

    print("Factorial:", result)
