amount=int(input())
discount=(20*(amount>10000) or 10*(amount>5000) or 5*(amount>2000))
bill=amount-(amount*discount//100)
print("final bill:",bill)
