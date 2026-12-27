def triangle(n):
    for i in range(n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        for j in range(n - i):
            print(" ", end="")
        print("")


def inverted_triangle(n):
    for i in range(n+1):
        for j in range(i):
            print(" ", end="")
        for j in range((2*n)-(2*i +1)):
            print("*", end="")
        for j in range(i):
            print(" ", end="")
        print("")

def diamond(n):
    triangle(n)
    inverted_triangle(n)

def right_angled_triangle(n):
    def upper(n):
        for i in range(n):
            for j in range(i):
                print("*", end="")
            print(" ")

    def lower(n):
        for i in range(n):
            for j in range(n-i):
                print("*", end="")
            print(" ")

    upper(n)
    lower(n)

def hollow_dimond(n):
    def upper(n):
        for i in range(1,n):
            for j in range(n-i):
                print(" ", end="")
            for j in range(2*i-1):
                print("*", end="")
            for j in range(n-i):
                print(" ", end="")
            print("")
    def lower(n):
        for i in range(n):
                for j in range(i):
                    print(" ", end="")
                for j in range((2 * n) - (2 * i + 1)):
                    print("*", end="")
                for j in range(i):
                    print(" ", end="")
                print("")
    upper(n)
    lower(n)

hollow_dimond(4)