char = input("Enter a character:")
if(len(char)!=1):
    print("Please enter a siongle character")
elif(char.isupper()):
    print("Uppercase character")
elif(char.islower()):
    print("Lowercase letter")
elif(char.isdigit()):
    print("Digit")
else:
    print("Special character")
