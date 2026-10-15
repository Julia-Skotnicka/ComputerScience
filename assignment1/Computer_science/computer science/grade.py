grade= input ('Enter your mark: ')
grade= float(grade)

if grade>90:
    print('Your grade is: A')
elif grade>80 and grade<=90:
    print('Your grade is: B')
elif grade>=60 and grade<=80:
    print('Your grade is: C')
else:
    print('Your grade is: D')