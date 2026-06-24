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

'''user_input = int(input())
a = user_input // 100
b = (user_input /10) % 10
c = user_input % 10

if (a % 2 == 1 and a != 9) or (b % 2 == 1 and b != 9) or (c % 2 == 1 and c != 9):
    print(user_input)'''

'''num = int(input('Number: '))
a = num // 100
b = num % 100 // 10
c = num % 10 % 10

cnt = 0

if a % 5 == 0 or a % 2 == 0:
    cnt += 1
if b % 5 == 0 or b % 2 == 0:
    cnt += 1
if c % 5 == 0 or c % 2 == 0:
    cnt += 1
if cnt >= 2:
    print(num)
else:
    print(num + 1)'''

'''
Напишите программу, для вычисления корней квадратного уравнения вида: ax2+bx+c=0, которая принимает от пользователя 
значения коэффициентов a, b и c, причем с проверкой условия: a≠0.

from math import sqrt
a, b, c = float(input('1st: ')), float(input('2nd: ')), float(input('3rd: '))
if a == 0:
    print('уравнение не квадратное')
D = b ** 2 - 4 * a * c
D_sqrt = 0
if D < 0:
    print('нет решений')
elif D == 0:

    print((-b)/(2*a))
else:
    D_sqrt = sqrt(D)
    x1 = (-b - D_sqrt)/(2*a)
    x2 = (-b + D_sqrt)/(2*a)
    print(x1, x2)'''

'''match <выражение>:
    case <шаблон1>:
        <Действие1>
    case _:
        <Действие по умолчанию>
        
value = 3
match value:
    case 1 | 2:
        print("Один или два")
    case 3 | 4:
        print('Три или четыре')
    case _:
        print("Другое значение")

match value:
    case x:
        print(x)'''


'''point = (0,0)

match point:
    case (0,0):
        print('In start')
    case (0, y):
        print(0,y)
    case (x, 0):
        print(x,0)
    case(x,y):
        print('random')'''


'''value = int(input(': '))

match value:
    case x if x > 0:
        print(x,' - more than zero')
    case x if x < 0:
        print(x,' - less than zero')
    case _:
        print('zero')'''


'''value = int(input(': '))
data = value / 10 if value > 10 else value % 10
print(type(data))'''

'''month = int(input(': '))
match month:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        print(31)
    case 4 | 6 | 9 | 11:
        print(30)
    case 2:
        print(28)
    case _:
        print('Alarm')'''

"""age = int(input(': '))
match age:
    case x if x < 7:
        print('Дошкольник')
    case x if x >= 7 and x < 18:
        print("Школьник")
    case x if x >= 18 and x < 22:
        print('Студент')
    case x if x >= 22 and x < 65:
        print('Рабочий')
    case _:
        print("Пенсионер")"""


'''CALCULATOR

operation = input('Operation: ')
first = float(input('First: '))
second = float(input('Second: '))

if operation == '+':
    print(first + second)

elif operation == '-':
    print(first - second)

elif operation == '*':
    print(first * second)

elif operation == '/':
    print(first / second)'''

"""
Пользователь вводит координаты точки (x, y). Используя match-case, определите, в какой четверти координатной плоскости 
находится точка, или на какой оси.
"""

x = int(input())
y = int(input())

match (x,y):
    case (0,0):
        print('Начало координат')
    case (0, _):
        print('Точка на оси Оу')
    case (_, 0):
        print('Точка на оси Ох')
    case (x,y) if x > 0 and y > 0:
        print('Первая четверть')
    case (x, y) if x > 0 and y < 0:
        print('Четвертая четверть')
    case (x, y) if x < 0 and y > 0:
        print('Вторая четверть')
    case (x, y) if x < 0 and y < 0:
        print('Третья четверть')
