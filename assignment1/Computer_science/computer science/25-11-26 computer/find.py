text= input ("Enter some text: ")
word= input ("Enter a word to find: ")
position= text.find(word)
if position<=-1:
    print("This word isn't in the text")
else:
    print(f"The position of {word} is {position}")