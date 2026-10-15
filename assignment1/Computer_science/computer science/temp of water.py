temp= input('Enter the temperature of water: ')
temp= int(temp)
if temp>100:
    print("It's physical state is a Gaseous State.")
elif temp<0:
    print("It's physical state is a solid.")
else:
    print("It's physical state is a liquid.")
