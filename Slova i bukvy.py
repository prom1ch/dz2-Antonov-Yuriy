word = input()

short_word = word
long_word = word

while True:
    word = input()
    if word == 'стоп':
        break

    if len(word) < len(short_word):
        short_word = word

    if len(word) > len(long_word):
        long_word = word

ok = True

for letter in short_word:
    if letter not in long_word:
        ok = False

if ok:
    print('ДА')
else:
    print('НЕТ')
