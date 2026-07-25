#11.Alphabet Range Check.Input a lowercase alphabet.
alpha = str(input("Enter the alphabet : "))
if(len(alpha)!=1):
    print("Enter only one alphabet")
else:  
    if(alpha.isalpha()==False):
        print("Enter alphabet only")
    elif(alpha <= 'm'):
        print("First half")
    else:
        print("Second half")


