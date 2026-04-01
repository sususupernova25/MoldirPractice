num_str = input()
n = len(num_str)
total = 0

for digit in num_str:
    total += int(digit) ** n

print(total == int(num_str))
