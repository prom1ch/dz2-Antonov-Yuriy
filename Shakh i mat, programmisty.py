n = int(input())
for i in range(n, 0, -1):
    line = ''
    for j in range(n):
        line += chr(ord('A') + j) + str(i) + ' '
    print(line.rstrip())
