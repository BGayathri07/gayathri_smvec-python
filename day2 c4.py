
percent=int(input("enter percentage:"))
sports=input("enter status of medal yes/no? :")
eligible_p =percent>=90
eligible_s =sports=="yes"

eligible= eligible_p or eligible_s
print("eligible for addmission:",eligible)
