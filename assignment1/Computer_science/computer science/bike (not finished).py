cost=input('Enter the cost of your bike: ')
cost=float(cost)
if cost>=10000:
    tax=(cost*0.15)
    print('The road tax will be:' ,tax)
elif cost>5000 and cost<=10000:
    tax=(cost*0.10)
    print('The road tax will be:' ,tax)
else:
    tax=(cost*0.05)
    print('The road tax will be:' ,tax) 