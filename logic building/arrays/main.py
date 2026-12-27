#highst frequency counter

num =[1, 2, 2, 3, 1, 2]
def highest_freq(num: list):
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
#
# highest_freq(num)

s = "banana"
def character_frequncy(n):
    seen = {}
    for char in s:
        if char not in seen:
            seen[char] = 1
        else:
            seen[char] += 1

    highest = max(seen.values())
    for key, value in seen.items():
        if value == highest:
            print(f"highest frequency is {key} occuring {value} times")

character_frequncy(s)