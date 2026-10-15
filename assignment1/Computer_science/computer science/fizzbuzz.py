num= input ("Enter a number: ")
num= int (num)
if num%3==0 and num%5==0:
    print('FizzBuzz')
elif num%5==0:
    print("Buzz")
elif num%3==0:
    print('Fizz')
else:
    print("This number isn't divisable by 3 nor 5.")