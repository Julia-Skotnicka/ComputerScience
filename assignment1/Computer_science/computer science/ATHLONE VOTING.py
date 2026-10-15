Ath= input ("Are you living in Athlone? (Enter Y or N): ")
if Ath=="Y":
    age= input ("How old are you?: ")
    age=int(age)
    if age>=18:
        print("You can vote.")
    else:
        print("You must be 18 years or older to vote.")
else:
    print("You must live in athlone to vote.")