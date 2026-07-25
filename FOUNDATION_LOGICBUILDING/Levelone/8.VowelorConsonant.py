#8 Vowel or Consonant
char = input("Enter a Character : ")
if len(char) != 1:
    print("Please enter only one character.")
elif( char in "aeiouAEIOU"):
    print(char,"is a vowel.")
elif(char.isalpha()):
    print("Character is a constant.")
else:
    print("Invalid input. Please enter an alphabetic character.")