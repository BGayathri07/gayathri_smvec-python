a=input()
alpha=0
dig=0
sp=0
special=0
for i in a:
    if i.isalpha():
        alpha+=1

    elif i.isdigit():
        dig+=1
    elif i.isnumeric():
        special=0
    elif i == " ":
        sp+=1
    
    else:
        print("invalid")
print(alpha)
print(dig)
print(special)
print(sp)
