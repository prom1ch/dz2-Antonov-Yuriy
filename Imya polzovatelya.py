s = input()
n = 'abcdefghijklmnopqrstuvwxyz0123456789_'
for i in s:
    if i not in n:
        print('Неверный символ:', i)
        break
else:
    print('OK')
