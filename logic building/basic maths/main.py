def count_digit(n):
    value = abs(n)

    count = 0

    while value > 0:
        value //= 10
        count += 1

    print(count)

# count_digit(310)

def count_odd_digits(n):
    value = abs(n)

    count = 0

    while value > 0:
        digit = value % 10
        if digit % 2 != 0:
            count += 1

        value //=10

    print(count)

# count_odd_digits(31)