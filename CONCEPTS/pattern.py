# traingle creation-----

def tri_line():
    line = int(input("Enter line of traingle - "))
    for i in range(1,line+1):
        for j in range(i):
            print("* ", end=" ")
        print()

    return line

tri_line()

