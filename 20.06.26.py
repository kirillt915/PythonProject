'''h = 2160
w = 3840
i = 24
V = h * w * i
memory_card = 16 * 2**33
images_per_card = int(memory_card / V)
remind_photos = 3742 % images_per_card

print(remind_photos)'''


'''t, k, i, eta = 120, 2, 16, 56*10**3
bitrate = 32000
print(120*2*16*56000 / 32000)'''

'''from math import log2

w = 1024
h = 768
i = log2(2**30)
h_2 = 600
w_2 = 800
i_2 = log2(2**28)
num = 100
memorise = h * w * i
compresed = h_2 * w_2 * i_2
ans = (memorise - compresed) * num // 2**13
print(ans)'''


'''
При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 7 символов и содержащий только символы 26-символьного набора строчных латинских букв и десяти арабских цифр. В базе данных для хранения сведений о каждом пользователе отведено одинаковое и минимально возможное целое число байт. При этом используют посимвольное кодирование паролей, все символы кодируют одинаковым и минимально возможным количеством бит. Кроме собственно пароля, для каждого пользователя в системе хранятся дополнительные сведения, для чего отведено 9 байт на одного пользователя.
Определите объём памяти (в байтах), необходимый для хранения сведений о 30 пользователях. 
В ответе запишите только целое число – количество байт
Объем всего сообщения (памяти) (I) вычисляется по формуле:
I=L⋅i 
Здесь:
L — длина сообщения (количество символов)
i — вес одного символа сообщения
Для нахождения веса одного символа (i) можно воспользоваться такой формулой:
i=log2N 
Здесь:
N — можность алфавита, то есть количество уникальных символов 
(например, 10 цифр, 26 букв латинского алфавита и т.д.)


import math

L = 7
N = 36
other = 9
users = 30
i = math.ceil(math.log2(N))
I = math.ceil((L * i) / 8)
I30 = (I + other) * 30
print(I30)
'''

'''import math
L = 5
N = 7840 + 10
i = math.ceil(math.log2(N))
Num = 22528
I = math.ceil(L * i / 8)
ans = I * Num / 2**10
print(ans)'''

'''import math
N = 10 + 26 + 2013
I_all = 709 * 1024
num = 2050
I = math.ceil(I_all / num)
i = math.ceil(math.log2(N))
L = math.ceil(I * 8 /i)
print(L, i)'''

'''a = 13

if a < 0:
    print("hello")
    print('hello')
    print('hello')
elif a == 1:
    print(4321)
elif a == 2:
    print(432100)
else:
    print('1234', type('1234'))'''

'''if 0:
    print('раз')
if 'hello':
    print('два')
if [0]:
    print('три')'''

'''user = int(input('Введите число: '))
if user % 2 ==0:
    print('Четное')
else:
    print('Нечетное')'''

'''user = int(input('Введите год: '))
if ((user % 4 == 0) and (user % 100 != 0)):
    print('visokosniy')
else:
    print('ne visokosniy')'''

user_input = int(input())
a = user_input // 100
b = (user_input /10) % 10
c = user_input % 10

if (a % 2 == 1 and a != 9) or (b % 2 == 1 and b != 9) or (c % 2 == 1 and c != 9):
    print(user_input)

