
# name = True
# name2 = False
#< > == <= >= !=
#== и != работает для всех типов данных
'''print(10 > 3) #результат сравнения всегда bool
print([1,2,3] == list((1,2,3)))
print(1.1 > 1) #нельзя сравнивать разные типы данных кроме float и int'''

'''num1 = [1,2,3]
num2 = [1,2,3]
print(num1 is num2)'''

'''str_1 = 'hello'
print('ll' in str_1)

list_1 = [12, 3, 3, 5, 4, 45]
print(2 in list_1)'''

'''str_1 = 'hello'
print('ll' not in str_1)
print(not('ll' in str_1))'''

#not and or
# == >=
'''print(True and False)
#0 0 0
#0 1 0
#1 0 0
#1 1 1

print(True or False)
#0 0 0
#0 1 1
#1 0 1
#1 1 1

print(not True)
print(not False)
#0 -> 1
#1 -> 0'''

#импликация
'''A -> B'''
'''
0 0 1
0 1 1
1 0 0
1 1 1
'''
'''a = True
b = False
print(a <= b)'''

#1 1 1
#0 0 1
#1 0 0
#0 1 0


#исключающее "или" -> (+)
#(+)
#^
#0 0 0
#0 1 1
#1 0 1
#1 1 0
'''a = True
b = False
print(a ^ b)
print((a or b) and (a != b))'''

#стрелка Пирса, отрицание дизъюнкции
'''a = True
b = False
print(not(a or b))'''
#0 0 1
#0 1 0
#1 0 0
#1 1 0

#штрих Шеффера, A | B, not(A and B)
#0 0 1
#0 1 1
#1 0 1
#1 1 0

#Алгебра логики
#1 - ()
#2 - not
#3 - and
#4 - or
#5 - A -> B
#6 - эквивалентность
#B Python
#1 - ()
#2 - **
#3 - (*, /, %, //)
#4 - (+, -)
#5 - (>, <, >=, ==, <=, !=)
#6 - not
#7 - and
#8 - or

'''Системы счисления'''
# a = '123A3A'
#int(строка, система счисления)
# print(int(a, 16))

#двоичное представление
#a = 5
#print(bin(a))

#восьмеричное представление
#print(oct(8))

"""o - восьмеричное
x - шестнадцатиричная
b - двоичное
print(format(20,"o"))"""

#print(f'{20:o}')

#импорт название
import math

'''print(math.log10(100))
print(math.sqrt(100))
print(100**(1/2))'''

'''a = 10.7
print(int(a), a // 1, math.floor(a), math.ceil(a))

print(round(a)) #round() - округление по математическим правилам'''

'''x = y = w = 1
z = 0
print(x == y and z <= w)

x = w = 1
y = z = 0
print((x == y) or ((y or z) <= x))'''

'''n1,n2,n3 = 10,15,17
step1 = n3 - n2
step2 = n2**2
step3 = step1 + (n3 % 3)

print(oct(step3//step2))'''

#4*x + 1B_16 - 67_8
'''num = int("1B", 16)
num1 = int('67', 8)
x = (num1 - num) / 4
print(x)'''



