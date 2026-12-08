a=input()
for i in a:
    if i.islower():
        print(i.upper())
    elif i.isupper():
        print(i.lower())
    else:
        print("invalid")
    
