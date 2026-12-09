s1 = input()
s2 = input()
bulls = 0
cows = 0
rest1 = ''
rest2 = ''
for i in range(len(s1)):
    if s1[i] == s2[i]:
        bulls += 1
    else:
        rest1 += s1[i]
        rest2 += s2[i]
for c in rest1:
    if c in rest2:
        cows += 1
        rest2 = rest2.replace(c, '', 1)
print(bulls, cows)
