import random
num1 = eval(input('Enter any number between 1 and 10'))
randomnumber = random.randint(1,10)
if num1==randomnumber:
    print('numbers are matching')
else:
    print('numbers are not matching')