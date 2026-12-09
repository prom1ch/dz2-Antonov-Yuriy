n = int(input())

result = ''
for i in range(n):
    s = input()
    if len(s) >= 4 and s[0] == '#' and s[1] == '#' and s[2] == '#' and s[3] == '#':
        continue
    if len(s) >= 2 and s[0] == '%' and s[1] == '%':
        s = s[2:]
    result = result + s + '\n'

print(result, end='')
