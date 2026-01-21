
def what_func():
    what_function = input("What function? add(a) subtract(s) divide(d) times(t)?: ")
    if what_function == "a":
        def add():
            # why tf is my autocorrect spanish now TwT
            first_num = int(input("Digite um numero: "))
            second_num = int(input("Digite outro numero: "))
            print(first_num + second_num)
        add()

    elif what_function == "s":
        def subtract():
            first_num = int(input("Digite um numero: "))
            second_num = int(input("Digite outro numero: "))
            print(first_num - second_num)
        subtract()
    elif what_function == "t":
        def multiply():
            first_num = int(input("Digite um numero: "))
            second_num = int(input("Digite outro numero: "))
            print(first_num * second_num)
        multiply()
    elif what_function == "d":
        def divide():
            first_num = int(input("Digite um numero: "))
            second_num = int(input("Digite outro numero: "))
            print(first_num / second_num)
        divide()
    else:
        print("Invalid input")

what_func()