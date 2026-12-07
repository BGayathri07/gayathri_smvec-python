s_pin=1234
pin=int(input("enter 4 digit number:"))
crt=(1000>=pin<=9999)
if not crt:
    print("invalid pin format")

else:   
    if(pin!=s_pin):
        print("Incorrect pin")
    else:
        print("pin is correct")

