#highst frequency counter

num =[1, 2, 2, 3, 1, 2]
def highest_freq(num):
    digit = len(num)

    seen = {}

    for i in range(digit):
        if num[i] not in seen:
            seen[num[i]] = 1
        else:
            seen[num[i]] += 1

    highest = max(seen.values())
    for key, value in seen.items():
        if value == highest:
            print(f"highest frequency is {key} occuring {value} times")

highest_freq(num)
