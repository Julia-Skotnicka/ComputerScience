bill = input('How much is the bill?: ')
bill = float(bill)
diners = input('How many people ate?: ')
diners = float(diners)
total = bill / diners
print('Each person will pay' , total , 'euro')