ang1= input ("Enter your first angle: ")
ang1=float(ang1)
ang2= input ("Enter you second angle: ")
ang2=float(ang2)
ang3=input ("Enter your third angle: ")
ang3= float(ang3)
tri=(ang1 + ang2 + ang3)
if tri==180 and ang1>0 and ang2>0 and ang3>0:
    print("This is a valid triangle")
else:
    print("This is not a valid triangle")