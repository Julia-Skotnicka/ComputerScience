year= input("Enter year: ")
year= int(year)
month= input ("Enter month: ")
if month=="January":
    print("January has 31 days.")
elif month=="February":
    if year%4==0 and not year%100==0:
        print("February has 29 days")
    elif year%4==0 and year%100==0 and year%400==0:
        print("February has 29 days")
    else:
        print("February has 28 days")
elif month=="March":
    print("March has 31 days")
elif month=="April":
    print("April has 30 days")
elif month=="May":
    print("May has 31 days")
elif month=="June":
    print("June has 30 days")
elif month=="July":
    print("July has 31 days")
elif month=="August":
    print("August has 31 days")
elif month=="September":
    print("September has 30 days")
elif month=="October":
    print("October has 31 days")
elif month=="November":
    print("November has 30 days")
elif month=="December":
    print("December has 31 days")
else:
    print("This is not a month of the year, its spelt incorrectly or not capitalised") 