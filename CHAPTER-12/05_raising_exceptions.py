a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

if(b == 0):
    raise ZeroDivisionError("Hey our program is not meant to dividenumbers by zero")
else:
    print(f"The divison a/b is {a/b}")