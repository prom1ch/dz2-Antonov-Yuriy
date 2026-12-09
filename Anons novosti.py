max_len = int(input())
n = int(input())

result = ''
for i in range(n):
    s = input()
    if len(s) <= max_len:
        result = result + s + '\n'
    else:
        shortened = ''
        for j in range(max_len - 3):
            shortened = shortened + s[j]
        result = result + shortened + '.' * min(3, max_len) + '\n'

print(result, end='')
