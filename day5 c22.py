count=0
count_a=0
count_b=0
while True:
    option=input("enter option")
    match option:
               case "register":
                   n=input(" enter name")
                   a=int(input(" enter age:"))
                   count+=1
                   if (a>=60):
                       count_a+=1
                   if a<=18:
                       count_b+=1
                   
               case "exit":
                   print("exited")
                   break
print("register patient:",count)
print("above 60:",count_a)
print("below 18:",count_b)
               
