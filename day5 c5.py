n=int(input())
candidate=n+1
while True:
    temp=candidate
    reverse = 0
    while temp>0:
        digit = temp%10
        reverse = reverse*10+digit
        temp//=10
    if candidate == reverse:
        print(candidate)
        break
    candidate +=1
    
                            
