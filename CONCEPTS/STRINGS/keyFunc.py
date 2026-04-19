# .count()

# main_str = "Kabir want to learn python!"
# total = main_str.count('a')
# print(total)

    # from range
# main_str = "Kabir want to learn python!"
# total = main_str.count('a',3,20)
# print(total)  


# amount  = int(input("Enter total shopping amount = "))

# if amount >= 10000:
#     print("Your are eligible for discount!")
# elif amount >= 1 and amount < 9999:                                                                                                                                                                                                                                                          
#     print("Sorry!")
# else:
#     print("Please enter correct amount!")

# a = [2,4,5,3,7,8,8]

# new = a.pop(3)

# print(a)


num = int(input("Row = "))

for i in range(1, num+1):
    for j in range(num-i, 0, -1):
        print(" ", end=" ")

    for k in range(1,i+1):
        print("*", end=" ")
    print()



