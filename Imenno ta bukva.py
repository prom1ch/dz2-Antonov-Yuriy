message = input()
num_str = input()
letter = input()

is_number = True
if len(num_str) == 0:
    is_number = False
else:
    for c in num_str:
        if c < '0' or c > '9':
            is_number = False
            break

if is_number == False:
    print('ОШИБКА')
else:
    num = int(num_str)
    if len(letter) != 1:
        print('ОШИБКА')
    elif num < 1 or num > len(message):
        print('ОШИБКА')
    elif message[num - 1] == letter:
        print('ДА')
    else:
        print('НЕТ')
