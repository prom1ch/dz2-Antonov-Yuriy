n = int(input())

result = ''
for i in range(n):
    s = input()
    if s[:3] == 'не ' or s[:3] == 'Не ':
        s = s[3:]
    result = result + s + '\n'

print(result, end='')
