s={
    "name":["arun","kumar","ravi","bala"],
    "salary":[25000,40000,35000,20000]
    }
th=int(input())
for i in range(len(s["name"])):
    if s["salary"][i]>th:
        print(s["name"][i])
