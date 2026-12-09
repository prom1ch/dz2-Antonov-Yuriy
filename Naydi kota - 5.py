n = int(input())

result = ''
for i in range(1, n + 1):
    s = input()
    for j in range(len(s) - 2):
        if s[j] == 'к' and s[j + 1] == 'о' and s[j + 2] == 'т':
            result = result + str(i) + ' ' + str(j + 1) + '\n'
            break

print(result, end='')
