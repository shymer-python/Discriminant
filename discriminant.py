import math
import os 
choose =str(input('Сhoose your language ru/en: '))
def en(a, b, c, D):
    print(f'a = {a}, b = {b}, c = {c}') 
    print('Discriminant = ',b*b - 4*a*c) 
    if D > 0:
        sqrt_disc = math.sqrt(D)
        print('x1 = ', ((-b + sqrt_disc)/(2 * a)))
        print('x2 = ', ((-b - sqrt_disc)/(2 * a)))
    elif D == 0 :
        sqrt_disc = 0 
        print('x = ', -b / (2 * a))
    else:
        print('There are no roots.')
def ru(a, b, c, D):
    print(f'a = {a}, b = {b}, c = {c}') 
    print('Дискриминант = ',b*b - 4*a*c) 
    if D > 0:
        sqrt_disc = math.sqrt(D)
        print('x1 = ', ((-b + sqrt_disc)/(2 * a)))
        print('x2 = ', ((-b - sqrt_disc)/(2 * a)))
    elif D == 0 :
        sqrt_disc = 0 
        print('x = ', -b / (2 * a))
    else:
        print('Корней нет.')
if choose == 'ru':
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('-----------------------------------')
        a, b, c = map(int, input('Введите a b c: ').split()) 
        D  = b*b - 4*a*c 
        ru(a, b, c, D)
        leave = str(input('Выход y/n: ').lower())
        if leave == 'y':
            break
        elif leave == 'n':
            os.system('cls' if os.name == 'nt' else 'clear')
        else:
            print('Неверный ввод.')
            print('-----------------------------------')
                
elif choose == 'en':
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('-----------------------------------')
        a, b, c = map(int, input('Enter a b c: ').split()) 
        D  = b*b - 4*a*c 
        en(a, b, c, D)
        leave = str(input('Exit y/n: ').lower())
        if leave == 'y':
            break
        elif leave == 'n':
            os.system('cls' if os.name == 'nt' else 'clear')
        else:
            print('Input error.')
            
