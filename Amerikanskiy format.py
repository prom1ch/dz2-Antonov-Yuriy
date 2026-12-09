s = input()
result = '+1('
for i in range(3):
    result = result + s[i]
result = result + ')'
for i in range(3, 6):
    result = result + s[i]
result = result + '-'
for i in range(6, 10):
    result = result + s[i]
print(result)
