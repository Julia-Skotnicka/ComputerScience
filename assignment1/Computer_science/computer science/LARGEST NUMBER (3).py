first= input ('Enter your first number: ')
first= float(first)
second= input ('Enter your second number: ')
second= float(second)
third= input ('Enter your third number: ')
third= float (third)
largest= first
if first<second:
    largest=second
if largest<third:
    largest=third
print(f'{largest} is the largest number')