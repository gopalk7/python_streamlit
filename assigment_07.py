# 1.Write a program to check if a number entered by the user is even or odd.
evenoddnum = int(input('Enter any number to check even or odd: '))
if evenoddnum %2 ==0:
    print(f'{evenoddnum} Number is even')
else:
    print(f'{evenoddnum} Number is odd')

# 2.Write a program to check whether a number is positive, negative, or zero.
number2 = int(input('Enter any number to check positive/negative/zero: '))
if number2 < 0:
    print(f'{number2} Number is negative..')
elif number2 == 0:
    print(f'{number2} Number is zero..')
else:
    print(f'{number2} Number is positive')

# 3.Write a program that takes two numbers and prints the larger one.

# 4.Ask the user to enter their age and check if they are eligible to vote (age >= 18).

# 5.Check if a number is divisible by both 5 and 11.

# 6.Check if a number is divisible by both 3 and 5.

# 7.Take an amount as input. If it's a multiple of 100 and less than balance, print "Withdrawal Successful", else print reason for failure.