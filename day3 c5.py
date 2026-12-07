amount=int(input())
cost=(2*(0<amount<100) or 3*(amount<200) or 5*(amount>200))
t_cost=amount*cost
print("total cost:",t_cost)
