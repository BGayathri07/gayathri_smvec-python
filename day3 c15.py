salary=int(input("enter salary:"))
a=int(input("enter experience:"))
if(a>=10):
    bonus1=salary*20//100
    print("final salary:",bonus1+salary)
elif(6<=a<10):
    print("final salary:",(salary*15//100)+salary)
elif(3<=a<=5):
    print("final salary:",(salary*10//100)+salary)
elif(a<3):
    print("final salary:",(salary*5//100 )+salary)
else:
    print("no bonus")
