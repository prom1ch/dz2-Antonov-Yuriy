s = input()
while len(s) > 2:
    print(s)
    new_s = ''
    for i in range(1, len(s) - 1):
        new_s = new_s + s[i]
    s = new_s
print(s)
