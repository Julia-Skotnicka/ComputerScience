num1= float(input ("Enter a number: "))
num2= float(input ("Enter another number: "))
ope= input("Enter an operator: ")

if(ope == "+"):
    ans = num1 + num2
    print(ans)
    
elif(ope == "-"):
    ans = num1 - num2
    print(ans)
elif(ope == "/"):
    ans = num1 / num2
    print(ans)
else:
    ans = num1 * num2
    print(ans)


    