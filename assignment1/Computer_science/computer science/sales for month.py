sales=input('Enter your total sales for a month: ')
sales= float (sales)
com1= (sales * 0.15)
com2= (sales * 0.05)
if sales>40000:
    print(f'Your commission for the month is {com1}')
else:
    print(f'Your commission for the month is {com2}')