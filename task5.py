s = input()
k = int(input())

if len(s) == 0:
    print("")
else:
    k = k % len(s)
    shifted = s[-k:] + s[:-k]
print(shifted)