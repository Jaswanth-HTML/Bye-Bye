valid = False

while not valid:
    try:
        num = int(input("Enter a number:- "))
        while num % 2 == 0:
            print('Bye Bye')
            valid = True
            break
    except ValueError:
        print("Invalid input")