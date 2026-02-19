


while True:
    try:
        num = int(input("Enter a number: "))
        break
    except ValueError:
        print("Invalid input. Please enter numbers only.\n")

for x in range(int(num)):
    print('*' * x)

