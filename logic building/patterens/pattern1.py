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

diamond(4)