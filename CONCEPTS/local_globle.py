# Local

def xyz(a,b):
    a = 10
    b = 20
    c = a * b
    return c 

r = xyz(5,6) #unable to use the value of 5,6 still output is 200
print(r)


# Globle

a = 100
print(a)


# Que----

def even_odd():
    num = int(input("Enter number to check = "))
    if num % 2 == 0:
        print("Even!")
    else:
        print("Odd!")

x = even_odd()


# using return

def even_odd():
    num = int(input("Enter number to check = "))
    if num % 2 == 0:
        return "Even!"
    else:
        return "Odd!"

x = even_odd()
print(x)