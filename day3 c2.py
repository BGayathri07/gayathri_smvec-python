math_input=int(input("enter  math mark:"))
science_input=int(input("enter  science mark:"))
math= math_input >=80
science =science_input>=80
avg =(math_input+science_input)/2
print(avg)
scholarship=math and science and avg>=85
print("scholarship possible is ",scholarship)
