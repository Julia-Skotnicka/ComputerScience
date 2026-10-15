bill= input ("Enter your bill: ")
bill= float (bill)
dis1= (bill * 0.15)
dis2= (bill * 0.1)
dis3= (bill * 0.05)
if bill>=2000:
    print(f"Your discount is {dis1}")
elif bill>=1500:
    print(f"Your discount is {dis2}")
elif bill>=1000:
    print(f"Your discount is {dis3}")
else:
    print(f"There is no discount your bill is {bill}")

