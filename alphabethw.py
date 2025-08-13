char=input("Enter a single character:")

if('A' <= char <= 'Z') or ('a'<= char<='z'):
    print("The character is an alphabet")
else:
    print("The character is a number")