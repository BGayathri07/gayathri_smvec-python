deposit=int(input())
if(deposit>=500000):
    anual_interest=(deposit*8//100)
elif(200000<=deposit<=500000):
    anual_interest=(deposit*6//100)
elif(500000<=deposit<=199999):
    anual_interest=(deposit*4//100)
else:
    anual_interest=(deposit*2//100)
print("Anual interest:",anual_interest)
print("maturiry amount:",anual_interest+deposit)
    
