number=int(input("Enter a number:"))
if number % 2 == 0:
    print('The number is even')
else:
    print('The number is odd')
    
if number % 4==0:
    print('The number is a multiple of 4')   

num = int(input("Enter a number to check:"))
check = int(input("Enter a number to divide by:"))    
if num % check==0:
    print(f'{num} is a multiple of {check}')
else:
    print(f'{num} is not a multiple of {check}')
    
    
    
    