# while loop
# "While loop works till condition will get false/breake"

# ""
# while condition
#     Statements
# ""

# For Loop
# ""
# for loop 3 fundamentals
#     1- start- 1
#     2- stop- 10
#     3- step- 

# for i in range(start, stop, step):
#     statements
# ""

# name = input("Please enter your name: ")
# # let need to print name 10 times

# x = 0
# while x <= 10:
#     print(name)
#     x += 1

# Example -1

# x = 1
# while x <= 10:
#     print(f"Now value is= {x} ")
#     x += 1

# Example -2

#want to print table of any no till 10

# num = int(input("Enter Number = "))

# i = 1
# while i <= 10:
#     # multi = num * i
#     # print(f"{num} * {i} = {multi}")
#     print(f"{num} * {i} = {num * i}")
#     i += 1

# Example - 3
# want to print * as per input number

# num = int(input("Line of star to print = "))

# i = 1
# while i <= num:
#     j = 1
#     while j <= i:
#         print("* ", end=" ")
#         j += 1
#     print()
    
#     i += 1

# -------------------------------------------------------------------------

# for i in range(1, 10, 2): # 2 is step adding 2 steps  
#     print(i)

# m = int(input("Start Num = "))
# n = int(input("Stop num = "))

# z = n + 1

# for i in range(m, z, 1):
#     print(m)
#     m += 1

# # Example - 1
# # Reverse number

# m = int(input("Start num = "))
# n = int(input("Stop num = "))

# for i in range(m, n-1, -1):
#     print(m)
#     m -=1


# Example - 2
# print all the numbers between 1-100 divisible by 3

for i in range(1, 100):
    if i % 3 == 0:
        print(i)
        i += 1
    else:
        i += 1