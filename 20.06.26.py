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

"""x = int(input())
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
        print('Третья четверть')"""

'''figure = input('Фигура: ')
side = 0
rad = 0
pi = 3.14
if figure == 'квадрат':
    side = float(input())
    print(side**2)
else:
    rad = float(input())
    print(rad**2 * pi)'''

'''
На вход программе подаются три кортежа с координатами: king = (x1, y1), rook = (x2, y2) и knight = (x3, y3). 
Это координаты Белого Короля, Черной Ладьи и Черного Коня на стандартной доске 8 × 8 (числа от 1 до 8). С помощью 
конструкции match-case и if определите статус Белого Короля.
Возможные исходы: «В безопасности», «Шах от ладьи», «Шах от коня», «Двойной шах» (если бьют оба), «Мат» (если объявлен 
шах, а королю абсолютно некуда ходить — проверку всех 8 соседних клеток короля нужно сделать вручную через условия).
Примечание: Фигуры не могут перепрыгивать друг друга (если конь или король закрывают линию ладьи, шах не считается). [1]


x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())


king = (1,0)
rook = (2,4)
knight = (6,7)
'''



'''a1 = 1
b1 = 5
a2 = 3
b2 = 8

if a1 > a2:
    left = a1
else:
    left = a2
if b1 < b2:
    right = b1
else:
    right = b2

if right > left:
    print('Промежуток пересечения ', left, right)

elif right == left:
    print(left)
else:
    print("нет пересечений")
'''

'''
Даны два числа: день и месяц (год не берем, считаем, 
что феврале всегда 28 дней). Проверьте, 
существует ли такая дата. Например, 31 июня — 
не существует, а 25 августа — существует. 
Выведите «Корректно» или «Ошибка».
'''

'''date = 30
month = 7
match month:
    case 2:
        if date > 28:
            print('Error')
        else:
            print('Correct')
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        if date > 31:
            print('Error')
        else:
            print('Correct')
    case 4 | 6 | 9 | 11:
        if date > 30:
            print('Error')
        else:
            print('Correct')'''

'''
Автомат принимает купюры 50, 100 и 200 рублей. Товар стоит X рублей ((X <= 200)). Пользователь вводит стоимость 
товара X и номинал купюры, которую он вставил.
Если денег не хватает — выведите «Недостаточно средств».
Если внесен правильный номинал — посчитайте сдачу и выведите ее количество минимальным числом монет номиналом 10, 5, 2 
и 1 рубль (используйте // и %).
'''

'''x = int(input('Product - '))
money = int(input('Summ - '))
if money < x and x <= 200:
    print('Денег не хватает')
#10, 5, 2, 1
else:
    if money == 50 or money == 100 or money == 200:'''


'''
Пользователь вводит расстояние поездки в километрах (целое число) и время суток (строку: «день» или «ночь»).
Первые 3 км стоят фиксированно 150 рублей (это минимальная стоимость поездки).
Каждый следующий километр стоит 20 рублей.
Если поездка совершается «ночью», то к итоговой стоимости добавляется наценка 30%.


s = int(input('Расстояние: '))
time = input('"день" или "ночь": ')
z = s - 3
summ = 150 + 20 * z
if time == "день":
    z = s - 3
    summ = 150 + 20 * z
    print(summ)
else:
    z = s - 3
    summ = 150 + 20 * z
    n_summ = summ * 1.30
    print(n_summ)
'''

'''
На вход программе подаются три числа: часы, минуты и секунды. Проверить, составляют ли они корректное время в 24-часовом 
формате (часы от 0 до 23, минуты от 0 до 59, секунды от 0 до 59). Если время правильное, выведите его в формате ЧЧ:ММ:СС. 
Если нет — выведите «Ошибка времени». Подсказка для формата: не используйте метод .format(), склеивайте строки или 
используйте f-строки с условиями для ведущих нулей.

h = int(input('hours: '))
m = int(input('minutes: '))
s = int(input('seconds: '))

if h < 24:
    if m < 60:
        if s < 60:
            print(f'{h}:{m}:{s}')
        else:
            print('TimeError')
    else:
        print('TimeError')
else:
    print('TimeError')'''


'''
На вход подается четыре целых числа — октеты IPv4 адреса (например: 192, 168, 1, 10).
Сначала проверьте валидность: каждый октет должен быть в диапазоне от 0 до 255. Если нет — «Невалидный IP».
Определите класс сети по первому октету:
Класс A: 1–126
Класс B: 128–191
Класс C: 192–223
Для 0, 127 и всего, что выше 223 — выведите «Служебный».
Используя match-case, проверьте, является ли IP-адрес «Частным» (локальным). Локальные диапазоны: 
10.0.0.0 — 10.255.255.255, 172.16.0.0 — 172.31.255.255, 192.168.0.0 — 192.168.255.255. В остальных случаях выведите 
«Публичный».
'''

# Пользователь вводит температуру и единицу измерения: C (Цельсий)
# или F (Фаренгейт). Программа конвертирует значение в другую
# шкалу и выводит результат с округлением до 1 знака после запятой.
# Формулы:
# из C в F: F = C * 9/5 + 32
# из F в C: C = (F - 32) * 5/9
# Если введена неверная единица — выведи ошибку.

'''temperature = int(input('Температура: '))
si = input('Цельсий или Фаренгейт: ')
if si == 'C':
    print('Вот температура в фаренгейтах', temperature * 9/5 + 32)
elif si == 'F':
    print((temperature- 32) * 5/9)
else:
    print('Error')'''


'''Пользователь вводит сумму покупки и количество накопленных бонусных баллов. Правила:
базовая скидка: 5% при сумме от 5000 ₽, 10% — от 10 000 ₽;
дополнительно: за каждые 100 баллов можно списать 1% от итоговой суммы (но не более 20% суммарной скидки);
баллы списываются только если их достаточно для получения хотя бы 1% скидки.
Выведи: итоговую сумму к оплате, сколько баллов списано, итоговый процент скидки.

summ = float(input())
bonus = int(input())
price = summ
if 5000 <= summ < 10000:
    price = summ * 0.95
elif 10000 <= summ:
    price = summ * 0.9
balls = bonus // 100
if balls > 20:
    balls = 20
print(price * (1 - (balls / 100)), balls * 100, balls)'''

'''num = 88
flag = True
user = int(input())
tries = 3
while flag:
    tries-=1
    if tries > 0:
        if user == num:
            print('ПОЗДРАВЛЯЮ!!1!!111')
            break
        elif user > num:
            print('меньше')
            user = int(input())
        else:
            print('больше')
            user = int(input())
    else:
        print('попытки кончились')
        break'''

'''a = abs(int(input('Number: ')))
k = 0
while a != 0:
    k += a % 10
    a = a // 10
print(k)'''

'''a = input()
counter = 0
summ = 0
while counter < len(a):
    summ += int(a[counter])
    counter += 1
print(summ)'''

'''n = int(input())
f = 0
list_1 = []
while n != f:
    f +=1
    if n % f == 0:
        print(f)'''

'''
Выведите квадраты чисел от 1 до 10. Если квадрат больше 50, остановите цикл. 
Если цикл завершился полностью, выведите "Все квадраты меньше 50".

a = 1
s = 0
flag = False
while a != 10:
    if a**2 <= 50:
        print(a**2)
        a += 1
    else:
        break'''

'''
Пользователь вводит число. Определите, является ли оно простым. Если да, выведите "Простое", иначе — "Составное".
Простым называется число, которое делится только на 1 и на самого себя

n = int(input())
if n > 1:
    g = 1
    flag = False
    while n - 1 > g:
        g += 1
        if n % g == 0:
            flag = True

if flag and n != 1 and n != 2:
    print('Число составное')
else:
    print('Простое')'''

'''user = input()
count = 0
string = ''
if len(user) >= 5:
    while count < 5:
        string += user[count]
        count += 1
    print(string)
else:
    print('Строка слишком короткая')'''

n = int(input())
count1 = 0
count2 = 0
while n != 0:
    if n%2 == 0:
        count1 += 1
































